from django.urls import path
from . import views

urlpatterns = [
    path('polls/', views.poll_list, name='poll_list'),
    path('vote/', views.cast_vote, name='cast_vote'),
    path('polls/<int:poll_id>/results/', views.poll_results, name='poll_results'),
    path('register/', views.register_user, name='register_user'),
    path('login/', views.login_user, name='login_user'),
    path('register-page/', views.register_page, name='register_page'),
    path('login-page/', views.login_page, name='login_page'),
    path('dashboard/', views.dashboard_page, name='dashboard_page'),
    path('create-poll/', views.create_poll, name='create_poll'),
    path('create-poll-page/', views.create_poll_page, name='create_poll_page'),
]
