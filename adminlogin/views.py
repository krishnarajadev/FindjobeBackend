from django.contrib.auth import authenticate

from rest_framework.decorators import (
    api_view,
    authentication_classes,
    permission_classes
)

from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import AllowAny, IsAdminUser
from rest_framework.authtoken.models import Token
from rest_framework.response import Response
from rest_framework import status


# =====================================
# ADMIN LOGIN
# =====================================

@api_view(['POST'])
@authentication_classes([])
@permission_classes([AllowAny])
def admin_login(request):

    mobile_number = request.data.get('mobile_number')
    password = request.data.get('password')

    # Required Fields Validation
    if not mobile_number or not password:

        return Response({
            'message': 'Mobile number and password are required.'
        }, status=status.HTTP_400_BAD_REQUEST)

    # Mobile Number Validation
    if (
        not isinstance(mobile_number, str)
        or len(mobile_number) != 10
        or not mobile_number.isascii()
        or not mobile_number.isdigit()
    ):

        return Response({
            'message': 'Enter a valid mobile number.'
        }, status=status.HTTP_400_BAD_REQUEST)

    # Password Validation
    if not isinstance(password, str):

        return Response({
            'message': 'Invalid password.'
        }, status=status.HTTP_400_BAD_REQUEST)

    # Authenticate Django User
    user = authenticate(
        request,
        username=mobile_number,
        password=password
    )

    # Verify Admin Permission
    if user is None or not user.is_staff or not user.is_active:

        return Response({
            'message': 'Invalid admin credentials.'
        }, status=status.HTTP_401_UNAUTHORIZED)

    # Generate Authentication Token
    token, created = Token.objects.get_or_create(user=user)

    # Login Successful
    return Response({
        'message': 'Login successful.',
        'token': token.key,
        'user': {
            'id': user.id,
            'mobile_number': user.username,
            'is_staff': user.is_staff
        }
    }, status=status.HTTP_200_OK)


# =====================================
# ADMIN LOGOUT
# =====================================

@api_view(['POST'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAdminUser])
def admin_logout(request):

    # Delete Authentication Token
    request.auth.delete()

    return Response({
        'message': 'Logout successful.'
    }, status=status.HTTP_200_OK)