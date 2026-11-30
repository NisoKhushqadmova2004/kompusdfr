from rest_framework import generics
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.filters import SearchFilter
from django_filters.rest_framework import DjangoFilterBackend
from .models import *
from .serializers import *
from .filters import MenuFilter, ComplaintFilter
from django.db.models import Avg, Count
from rest_framework.response import Response
from django.core.cache import cache



class MessListCreateView(generics.ListCreateAPIView):
    queryset = Mess.objects.all()
    serializer_class = MessSerializer
    permission_classes = [AllowAny]


class MenuItemListCreateView(generics.ListCreateAPIView):
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer
    permission_classes = [AllowAny]
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_class = MenuFilter
    search_fields = ['dish_name']

    def list(self, request, *args, **kwargs):
        cache_key = f"menu_items_{request.get_full_path()}"

        data = cache.get(cache_key)

        if data is not None:
            return Response(data)

        response = super().list(request, *args, **kwargs)

        cache.set(cache_key, response.data, 300)

        return response   


class MessDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Mess.objects.all()
    serializer_class = MessSerializer
    permission_classes = [AllowAny]


class MenuItemDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer
    permission_classes = [AllowAny]


class ComplaintListCreateView(generics.ListCreateAPIView):
    queryset = Complaint.objects.all()
    serializer_class = ComplaintSerializer
    permission_classes = [IsAuthenticated]

    filter_backends = [DjangoFilterBackend]
    filterset_class = ComplaintFilter

    def perform_create(self, serializer):
        serializer.save(student=self.request.user)


class ComplaintDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Complaint.objects.all()
    serializer_class = ComplaintSerializer
    permission_classes = [IsAuthenticated]

class RatingListCreateView(generics.ListCreateAPIView):
    queryset = Rating.objects.all()
    serializer_class = RatingSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class RatingDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Rating.objects.all()
    serializer_class = RatingSerializer
    permission_classes = [IsAuthenticated]



class MessStatisticsView(generics.GenericAPIView):
    queryset = Mess.objects.all()
    permission_classes = [AllowAny]

    def get(self, request, pk):
        mess = Mess.objects.get(id=pk)
        complaint_count = Complaint.objects.filter(mess=mess).count()
        average_rating = Rating.objects.filter(menu_item__mess=mess).aggregate(average=Avg('score'))
        return Response({'mess': mess.name,'complaint_count': complaint_count,'average_rating': average_rating['average']})