from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # This connects all the URLs from accounts/urls.py under the /accounts/ prefix
    path('accounts/', include('accounts.urls')), 
    
    # Keep your existing tasks URLs here (assuming the assignment had them set up)
    path('', include('tasks.urls')), 
]