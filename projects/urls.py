from django.urls import path
from . import views

app_name = 'projects'

urlpatterns = [
    path('list/', views.project_list_view, name='list'),
    path('create-project/', views.project_create_view, name='create'),
    path('favorites/', views.favorites_view, name='favorites'),
    path('<uuid:project_id>/', views.project_detail_view, name='detail'),
    path('<uuid:project_id>/edit/', views.project_edit_view, name='edit'),
    path('<uuid:project_id>/complete/', views.project_complete_view, name='complete'),
    path('<uuid:project_id>/toggle-participate/', views.toggle_participate_view, name='participate'),
    path('<uuid:project_id>/toggle-favorite/', views.toggle_favorite_view, name='favorite'),
]
