from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserViewSet, StudentDetailViewSet, VideoViewSet, VideoProgressViewSet

router = DefaultRouter()
router.register(r"users", UserViewSet)
router.register(r"student-details", StudentDetailViewSet)
router.register(r"videos", VideoViewSet)
router.register(r"video-progress", VideoProgressViewSet)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include(router.urls)),
]

