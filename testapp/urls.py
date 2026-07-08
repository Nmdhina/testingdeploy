from django.urls import path
from .views import *

urlpatterns = [
    path('dhina', view=dhina, name='dhina'),
    path('/', view=dhina1, name='dhina1'),
]