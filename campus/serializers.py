from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Mess, MenuItem, Complaint, Rating


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']


class MessSerializer(serializers.ModelSerializer):
    class Meta:
        model = Mess
        fields = '__all__'


class MenuItemSerializer(serializers.ModelSerializer):
    mess = MessSerializer(read_only=True)
    mess_id = serializers.PrimaryKeyRelatedField(queryset=Mess.objects.all(),source='mess',write_only=True)

    class Meta:
        model = MenuItem
        fields = '__all__'


class ComplaintSerializer(serializers.ModelSerializer):
    student = UserSerializer(read_only=True)
    mess = MessSerializer(read_only=True)
    mess_id = serializers.PrimaryKeyRelatedField(queryset=Mess.objects.all(),source='mess',write_only=True)

    class Meta:
        model = Complaint
        fields = '__all__'



class RatingSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    menu_item = MenuItemSerializer(read_only=True)
    menu_item_id = serializers.PrimaryKeyRelatedField(queryset=MenuItem.objects.all(),source='menu_item',write_only=True)

    class Meta:
        model = Rating
        fields = '__all__'
