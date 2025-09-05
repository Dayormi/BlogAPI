from django.urls import path
from . import views

urlpatterns = [
  path('', views.BlogListCreate.as_view(), name='blog-view-create'),
  path('<int:pk>/', views.BlogRetrieveUpdateDestroy.as_view(), name='update'),
]