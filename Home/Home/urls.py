from django.contrib import admin
from django.urls import path,include
from django.contrib.auth.views import LogoutView
from . import views
from StudentManagement import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('dashboard/',include("StudentManagement.urls")),
    path('logout/',LogoutView.as_view(next_page='/home/'), name='logout'),
    path('student/',include("student.urls")),
    path('authentication/',include("home_auth.urls")),
    path('',views.home, name='home'),  
]
#for displaying images 
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


    