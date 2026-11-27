from django.urls import path
from . import views

app_name = 'blog'

# NOTE: order matters. The slug converter also matches digits ("2026"),
# so the int-based year/month routes MUST come before the slug route.
urlpatterns = [
    path('', views.post_list, name='post_list'),                                   # /blog/
    path('<int:year>/', views.posts_by_year, name='posts_by_year'),                # /blog/2026/
    path('<int:year>/<int:month>/', views.posts_by_month, name='posts_by_month'),  # /blog/2026/11/
    path('<slug:slug>/', views.post_detail, name='post_detail'),                   # /blog/my-first-post/
]
