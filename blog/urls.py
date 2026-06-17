from django.urls import path
from .views import PostListCreateView, PostDetailView, CommentListCreateView
from .auth_views import register

urlpatterns = [
    path('posts/', PostListCreateView.as_view()),
    path('posts/<int:id>/', PostDetailView.as_view()),
    path('posts/<int:id>/comments/', CommentListCreateView.as_view()),

    # auth
    path('register/', register),
]