from django.contrib import admin
from .models import Mess, MenuItem, Complaint, Rating

admin.site.register(Mess)
admin.site.register(MenuItem)
admin.site.register(Complaint)
admin.site.register(Rating)