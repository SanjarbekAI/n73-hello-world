from django.urls import path

from pages.views import hello_world_view, currency_view

urlpatterns = [
    path('hello/', hello_world_view),
    path('currency/', currency_view),
]
