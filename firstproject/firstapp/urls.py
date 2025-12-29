from django.urls import path
from . import views

urlpatterns = [
    path("", views.hello_world),       # faqja kryesore
    path("menu/", views.menu_view),    # faqja e menuse
]