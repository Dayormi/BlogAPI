import django_filters
from api.models import Blog


class BlogsFilter(django_filters.FilterSet):
  class Meta:
    model = Blog
    fields = {
      'title' : ['exact', 'icontains'],
      'content' : ['exact', 'icontains'],
    }