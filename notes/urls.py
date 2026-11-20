from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add_note, name='add_note'),
    path('register/', views.register, name='register'),

    # Original secure Django LoginView:
    # path('login/', auth_views.LoginView.as_view(
    #     template_name='notes/login.html'
    # ), name='login'),

    # FLAW 4: Custom login view without password verification.
    path('login/', views.login_view, name='login'),

    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('note/<int:note_id>/', views.note_detail, name='note_detail'),
    path('vault/', views.vault, name='vault'),
    path('search/', views.search_notes, name='search_notes'),
]
