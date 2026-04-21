from django.contrib import admin
from django.urls import path
from tasks import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home),
    path('done/<int:id>/', views.mark_done),
    path('delete/<int:id>/', views.delete_task),
]
