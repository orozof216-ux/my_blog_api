from django.urls import path
from .views import (
    PostListCreateView,
    PostDetailView,
    CommentListCreateView,
    CommentDetailView,
)
from .auth_views import register

urlpatterns = [
    # Posts
    path('posts/', PostListCreateView.as_view()),
    path('posts/<int:id>/', PostDetailView.as_view()),

    # Comments
    path('posts/<int:id>/comments/', CommentListCreateView.as_view()),
    path('comments/<int:id>/', CommentDetailView.as_view()),

    # Auth
    path('register/', register),
]