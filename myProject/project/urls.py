from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("", views.Home),
    path("login",views.Login , name='login'),
    path("register", views.Register, name='register'),
    path("buyer", views.Buyer, name='buyer'),
    path("saller", views.Saller, name='saller'),
    path("logOut", views.LogOut, name='logOut'),
    path("apply/<int:apartment_id>", views.Apply, name='apply'),
    path('update_status/<int:apartment_id>', views.Update_status, name='update_status'),
    path('addApartment',views.AddApartment,name='addApartment')
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)