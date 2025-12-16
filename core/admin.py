from django.contrib import admin
from .models import Grade, Subject, Pupil, Mark

admin.site.site_header = "Chosen Generation Academy"
admin.site.site_title = "CGA CBC System"

admin.site.register(Grade)
admin.site.register(Subject)
admin.site.register(Pupil)
admin.site.register(Mark)
