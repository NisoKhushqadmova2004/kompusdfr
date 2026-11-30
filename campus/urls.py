from django.urls import path
from .views import *

urlpatterns = [
    path('messes/', MessListCreateView.as_view()),
    path('messes/<int:pk>/', MessDetailView.as_view()),
    path('menu/', MenuItemListCreateView.as_view()),
    path('menu/<int:pk>/', MenuItemDetailView.as_view()),
    path('complaints/', ComplaintListCreateView.as_view()),
    path('complaints/<int:pk>/', ComplaintDetailView.as_view()),
    path('ratings/', RatingListCreateView.as_view()),
    path('ratings/<int:pk>/', RatingDetailView.as_view()),
    path('messes/<int:pk>/stats/', MessStatisticsView.as_view()),
]
