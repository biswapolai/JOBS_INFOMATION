from django.contrib import admin
from testapp.models import HydJobs,PuneJobs,BangJobs
# Register your models here.
class AdminJobs(admin.ModelAdmin):
    list_display = ['date','company','title','eligibility','address','phonenumber']
admin.site.register(HydJobs,AdminJobs)
admin.site.register(PuneJobs,AdminJobs)
admin.site.register(BangJobs,AdminJobs)