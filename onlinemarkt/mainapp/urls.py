from django.urls import path
from . import views


urlpatterns = [
    path('', views.index, name='index'),
    path('detail-category/<int:id>', views.detail_category, name='detail_category'),
]