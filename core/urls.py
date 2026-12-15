from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.login, name='login'),
    path('pagina-principal/', views.pagina_principal, name='pagina_principal'),

    path(
        'logout/', auth_views.LogoutView.as_view(), name='logout'),
]
