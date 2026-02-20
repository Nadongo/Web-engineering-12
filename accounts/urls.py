from django.urls import path
from django.contrib.auth.views import LogoutView
from . import views

urlpatterns = [
    # Registration & Authentication
    path('signup/', views.SignUpView.as_view(), name='signup'),
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'), # We can use Django's built-in logout view directly

    # Account Management
    path('detail/', views.UserDetailView.as_view(), name='user_detail'),
    path('edit/', views.UserUpdateView.as_view(), name='user_update'),
    path('password_change/', views.CustomPasswordChangeView.as_view(), name='password_change'),
    path('delete/', views.UserDeleteView.as_view(), name='user_delete'),
]