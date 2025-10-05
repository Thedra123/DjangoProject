from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from .views_auth import signup

urlspatterns = [
    path('', views.listing_list,name='listing_list'),
    path('listing/<slug:slug>', views.listing_Detail,name='listing_detail'),

    path('my/', views.my_listing,name='myListing'),
    path('create/', views.listing_create,name='createListing'),
    path('edit/<slug:slug>', views.listing_update,name='updateListing'),
    path('delete/<slug:slug>', views.listing_delete,name='deleteListing'),

    path('login/', auth_views.LoginView.as_view(template_name='auth/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='listing_list'), name='logout'),
    path('signup/', signup, name='signup'),
]