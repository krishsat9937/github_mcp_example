
from django.urls import path
from .views import documentation_interface, generate_documentation


# Task 4: Add the URL of the documentation_interface view
# Task 11: Add the URL of the generate_documentation view
urlpatterns = [
    path('', documentation_interface, name='documentation_interface'),
    path('generate/', generate_documentation, name='generate_documentation'),
]