from django.urls import path # type: ignore
from . import views

urlpatterns = [
    path('', views.predict_view, name='predict'),  
]
