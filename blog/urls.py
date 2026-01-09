from django.urls import path
from . import views

urlpatterns = [
    path('blog/<int:pk>/', views.postDetail, name='post_detail')
]
