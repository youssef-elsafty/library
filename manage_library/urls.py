from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('books/', views.books, name='books'),
    path('<int:id>', views.update, name="update"),
    path("delete/<int:id>/", views.delete, name='delete'),
    # CORRECT: Remove the hardcoded 'ar/' prefix
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('category/delete/<int:id>/', views.delete_category, name='delete_category'),
    
]