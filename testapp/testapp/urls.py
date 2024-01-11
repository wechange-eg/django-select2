# -*- coding: utf-8 -*-
from __future__ import unicode_literals

from django.urls import include, path
from django.views.generic import TemplateView
from django.contrib import admin

admin.autodiscover()

urlpatterns = [
    path('admin/', include(admin.site.urls)),
    path('', TemplateView.as_view(template_name="index.html"), name='home'),
    path('test/', include('testapp.testmain.urls')),
    path('ext/', include('django_select2.urls')),
]
