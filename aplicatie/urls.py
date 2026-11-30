from django.urls import path, re_path
from . import views

urlpatterns = [
    path('',views.index, name='index_task_extra'),
    path('parse_dict',views.parse_d, name='parse_d'),
    path('pag',views.index, name="pag"),
    path('pag/<slug:slug>',views.aduna_numere, name="pag_dinamic"),
    path('liste',views.afiseaza_liste, name="liste"),
    re_path(r'^nume_corect/(?P<nume_complet>[A-Z][a-z]*(-[A-Z][a-z]*)?\+[A-Z][a-z]*)/?$', views.numara_nume, name='nume'),
    re_path(r'^subsir/[0-9]*(?P<subsir>[ab]+)[0-9]+/?$', views.cauta_subsir, name='cauta_subsir'),
]
