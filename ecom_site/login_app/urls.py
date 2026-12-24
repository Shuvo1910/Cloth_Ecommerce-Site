from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("",views.home, name = "home"),
    path("products/", views.products, name="products"),
    path("about/", views.about, name="about"),
    path("contact/", views.contact, name="contact"),
    path("signup/", views.signup, name="signup"),
    path("t_shirt/", views.t_shirt, name="t_shirt"),
    path("kids_item/", views.kids_items, name="kids_item"),
    path("pants/", views.pants, name="pants"),
    path("cosmetics/", views.cosmetics, name="cosmetics"),
    path('login_auth/', views.login_auth, name='login_auth'),
    path("logout/", views.logout_user, name="logout"),

]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)