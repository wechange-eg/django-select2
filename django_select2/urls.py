# -*- coding: utf-8 -*-
from __future__ import unicode_literals

from django.urls import path
from django_select2 import views

urlpatterns = [
    path("fields/auto.json", views.auto_response_view, name="django_select2_central_json"),
]
