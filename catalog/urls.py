from django.urls import path
from . import views

urlpatterns = [
      path("", views.product_list, name="product_list"),
    path("about/", views.about, name="about"),
    path("contacts/", views.contacts, name="contacts"),
    path("product/<int:pk>/", views.product_detail, name="product_detail"),
    path("request/", views.request_form, name="request_form"),
    path("request/check/", views.request_check, name="request_check"),
]
