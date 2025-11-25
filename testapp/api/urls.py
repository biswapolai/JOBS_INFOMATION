from django.urls import path,include
from rest_framework.routers import DefaultRouter
from testapp.api.views import hydJobscrud,bngJobscrud,puneJobscrud
router = DefaultRouter()
router.register('hydjobsinfo',hydJobscrud)
router.register('punejobsinfo',puneJobscrud)
router.register('bngjobsinfo',bngJobscrud)
urlpatterns = [
    path('',include(router.urls))
]