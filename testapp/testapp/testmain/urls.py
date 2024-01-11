# -*- coding: utf-8 -*-
from __future__ import unicode_literals

from django.urls import path
from testapp.testmain import views

urlpatterns = [
    path('single/model/field/', views.test_single_value_model_field, name='test_single_value_model_field'),
    path('single/model/field/<int:id>/', views.test_single_value_model_field1, name='test_single_value_model_field1'),

    path('multi/model/field/', views.test_multi_values_model_field, name='test_multi_values_model_field'),
    path('multi/model/field/<int:id>/', views.test_multi_values_model_field1, name='test_multi_values_model_field1'),

    path('mixed/form/', views.test_mixed_form, name='test_mixed_form'),

    path('initial/form/', views.test_init_values, name='test_init_values'),

    path('question/', views.test_list_questions, name='test_list_questions'),
    path('question/form/<int:id>/', views.test_tagging, name='test_tagging'),
    path('question/form/', views.test_tagging_new, name='test_tagging_new'),

    path('auto_model/form/', views.test_auto_multivalue_field, name='test_auto_multivalue_field'),

    path('auto_heavy/perf_test/', views.test_auto_heavy_perf, name='test_auto_heavy_perf'),

    path('get_search/get_search_test/', views.test_get_search_form, name='test_get_search_form'),

    path('issue76/', views.test_issue_73, name='test_issue_73'),
]
