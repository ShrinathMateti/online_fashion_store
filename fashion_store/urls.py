from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from . import views


urlpatterns = [
    path("",views.home,name='home'),
    path("register/",views.register,name='register'),
    path("login_user/",views.login_user,name='login_user'),
    path('logout/', views.logout_user, name='logout'),
    path("change_password/",views.change_password,name='change_password'),
    path("all/",views.all,name='all'),
    path("category/<str:foo>",views.category,name='category'),
    path("detail/<int:id>/",views.detail,name='detail'),
    path("search/",views.search,name='search'),
    path("cart_summary/",views.cart_summary,name='cart_summary'),
    path("checkout/",views.checkout,name='checkout')
    
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)