from django.shortcuts import render
from rest_framework import generics
from rest_framework.pagination import PageNumberPagination, LimitOffsetPagination
from .models import Blog
from .serializers import BlogSerializers
from .filters import BlogsFilter
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend


class BlogListCreate(generics.ListCreateAPIView):
  queryset = Blog.objects.all()
  serializer_class = BlogSerializers
  filterset_class = BlogsFilter
  filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
  search_fields = ['title', 'content']
  ordering_fields = ['title', 'content']

pagination_class = PageNumberPagination
pagination_class.page_size = 2
pagination_class.page_query_param = 'pagenum'
pagination_class.page_size_query_param = 'size'
pagination_class.max_page_size = 3

# pagination_class = LimitOffsetPagination

class BlogRetrieveUpdateDestroy(generics.RetrieveUpdateDestroyAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializers
    lookup_field = 'pk'

