import math
from django.db.models import Q
from django.utils import timezone
from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAdminUser, AllowAny
from .models import WalkInDrive
from .serializers import WalkInDriveSerializer


def get_walkins():
    return WalkInDrive.objects.select_related(
        'company', 'location', 'job_category', 'job_type', 'experience'
    )


def get_active_walkins():
    now = timezone.localtime()
    today = now.date()
    return get_walkins().filter(is_active=True).filter(
        Q(walkin_date__gt=today) |
        Q(walkin_date=today, end_time__gt=now.time())
    ).order_by('walkin_date', 'start_time')


class CreateWalkInDriveView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAdminUser]

    def post(self, request):
        serializer = WalkInDriveSerializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({'message': 'Walk-in drive created successfully', 'data': serializer.data}, status=status.HTTP_201_CREATED)


class GetAllWalkInDrivesView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAdminUser]

    def get(self, request):
        serializer = WalkInDriveSerializer(get_walkins().order_by('-created_at'), many=True, context={'request': request})
        return Response(serializer.data)


class UpdateWalkInDriveView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAdminUser]

    def put(self, request, pk):
        walkin = get_object_or_404(WalkInDrive, pk=pk)
        serializer = WalkInDriveSerializer(walkin, data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({'message': 'Walk-in drive updated successfully', 'data': serializer.data})


class DeleteWalkInDriveView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAdminUser]

    def delete(self, request, pk):
        walkin = get_object_or_404(WalkInDrive, pk=pk)
        walkin.delete()
        return Response({'message': 'Walk-in drive deleted successfully'})


class ActiveWalkInDrivesView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        serializer = WalkInDriveSerializer(get_active_walkins(), many=True, context={'request': request})
        return Response(serializer.data)


def calculate_distance(lat1, lon1, lat2, lon2):
    lat1, lon1, lat2, lon2 = map(math.radians, (lat1, lon1, lat2, lon2))
    a = math.sin((lat2-lat1)/2)**2 + math.cos(lat1)*math.cos(lat2)*math.sin((lon2-lon1)/2)**2
    return 6371 * 2 * math.asin(math.sqrt(max(0.0, min(1.0, a))))


class NearbyWalkInDrivesView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        try:
            latitude = float(request.query_params.get('latitude'))
            longitude = float(request.query_params.get('longitude'))
            radius = float(request.query_params.get('radius', 10))
        except (TypeError, ValueError):
            return Response({'error': 'Valid latitude and longitude are required'}, status=400)
        if not -90 <= latitude <= 90:
            return Response({'error': 'Invalid latitude'}, status=400)
        if not -180 <= longitude <= 180:
            return Response({'error': 'Invalid longitude'}, status=400)
        if radius not in [2, 5, 10, 25, 50]:
            return Response({'error': 'Radius must be 2, 5, 10, 25 or 50 km'}, status=400)
        nearby = []
        for walkin in get_active_walkins():
            try:
                lat, lon = float(walkin.latitude), float(walkin.longitude)
            except (TypeError, ValueError):
                continue
            if not (-90 <= lat <= 90 and -180 <= lon <= 180):
                continue
            distance = calculate_distance(latitude, longitude, lat, lon)
            if distance <= radius:
                nearby.append((distance, walkin))
        nearby.sort(key=lambda item: item[0])
        results = []
        for distance, walkin in nearby:
            data = WalkInDriveSerializer(walkin, context={'request': request}).data
            data['distance_km'] = round(distance, 2)
            results.append(data)
        return Response({'radius_km': radius, 'total_walkins': len(results), 'walkins': results})
