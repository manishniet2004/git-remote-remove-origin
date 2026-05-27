from django.urls import path
from .views import EmissionIngestionView, EmissionAnalyticsView, EmissionListView

urlpatterns = [
    path('ingest/', EmissionIngestionView.as_view(), name='emission-ingest'),
    path('analytics/', EmissionAnalyticsView.as_view(), name='emission-analytics'),
    path('list/', EmissionListView.as_view(), name='emission-list'),
]