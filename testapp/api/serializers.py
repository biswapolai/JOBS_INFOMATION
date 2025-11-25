from rest_framework import serializers
from testapp.models import HydJobs,BangJobs,PuneJobs

class HydJobserializer(serializers.ModelSerializer):
    class Meta:
        model = HydJobs
        fields = '__all__'
class PuneJobserializer(serializers.ModelSerializer):
    class Meta:
        model = PuneJobs
        fields = '__all__'
class BngJobserializer(serializers.ModelSerializer):
    class Meta:
        model = BangJobs
        fields = '__all__'