from rest_framework import viewsets
from testapp.api.serializers import HydJobserializer,PuneJobserializer,BngJobserializer
from testapp.models import HydJobs,PuneJobs,BangJobs

class hydJobscrud(viewsets.ModelViewSet):
    queryset = HydJobs.objects.all()
    serializer_class = HydJobserializer
class puneJobscrud(viewsets.ModelViewSet):
    queryset = PuneJobs.objects.all()
    serializer_class = PuneJobserializer
class bngJobscrud(viewsets.ModelViewSet):
    queryset = BangJobs.objects.all()
    serializer_class = BngJobserializer