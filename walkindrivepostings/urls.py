from django.urls import path

from .views import (
    CreateWalkInDriveView,
    GetAllWalkInDrivesView,
    UpdateWalkInDriveView,
    DeleteWalkInDriveView,
    ActiveWalkInDrivesView,
    NearbyWalkInDrivesView
)


urlpatterns = [

    # ADMIN APIs

    path(
        'admin/walkins/create/',
        CreateWalkInDriveView.as_view(),
        name='create-walkin'
    ),

    path(
        'admin/walkins/',
        GetAllWalkInDrivesView.as_view(),
        name='all-walkins'
    ),

    path(
        'admin/walkins/<int:pk>/update/',
        UpdateWalkInDriveView.as_view(),
        name='update-walkin'
    ),

    path(
        'admin/walkins/<int:pk>/delete/',
        DeleteWalkInDriveView.as_view(),
        name='delete-walkin'
    ),

    # PUBLIC APIs

    path(
        'walkins/active/',
        ActiveWalkInDrivesView.as_view(),
        name='active-walkins'
    ),

    path(
        'walkins/nearby/',
        NearbyWalkInDrivesView.as_view(),
        name='nearby-walkins'
    ),

]