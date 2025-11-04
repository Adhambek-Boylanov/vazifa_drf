from django.urls import path
from .views import *

urlpatterns = [
    path('create_post/',PostAPI.as_view(),name = "create_post"),
    path('posts/', PostListFilterAPI.as_view(), name='posts-list'),
    path('posts/<int:pk>/', PostDestroyUpdateAPI.as_view(), name='post-detail'),
    path('send_sms/', SendSmsApi.as_view(), name='sms_kod'),
    path('verify_check/', VerifyApi.as_view(), name='verify_check'),
]