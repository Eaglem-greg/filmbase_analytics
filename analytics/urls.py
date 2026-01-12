from django.urls import path
from . import views

urlpatterns = [
    path('top-pages/', views.top_pages_view, name='top_pages'),
    path('log-screen/', views.log_screen_resolution, name='log_screen_resolution'),
    path('all-views/', views.pageview_list_view, name='pageview_list'),
    path('pageview-list/', views.pageview_list_view, name='pageview_list'),
]