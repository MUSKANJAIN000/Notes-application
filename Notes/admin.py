from django.contrib import admin
from .models import Notes,Subject,Topic


admin.site.register(Subject)
admin.site.register(Topic)
admin.site.register(Notes)
