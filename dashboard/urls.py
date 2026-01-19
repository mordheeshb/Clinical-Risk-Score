from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard_home, name='dashboard_home'),
    path('patient/<uuid:patient_id>/', views.patient_detail, name='patient_detail'),
    path('patient/<uuid:patient_id>/add_vitals/', views.add_vitals, name='add_vitals'),
]
