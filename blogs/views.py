from rest_framework import viewsets, permissions
from .models import Blog, Comment, Like
from .serializers import (
    BlogListSerializer,
    BlogDetailSerializer,
    BlogCreateUpdateSerializer,
    CommentSerializer
)
from .permissions import IsAuthorOrReadOnly
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import action
from django.shortcuts import get_object_or_404


class BlogViewSet(viewsets.ModelViewSet):
    queryset = Blog.objects.all().order_by('-created_at')
    permission_classes = [permissions.IsAuthenticated, IsAuthorOrReadOnly]

    def get_serializer_class(self):
        if self.action == 'list':
            return BlogListSerializer
        elif self.action == 'retrieve':
            return BlogDetailSerializer
        return BlogCreateUpdateSerializer

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

    @action(detail=True, methods=['post'])
    def like(self, request, pk=None):
        blog = get_object_or_404(Blog, pk=pk)
        user = request.user

        like_obj = Like.objects.filter(user=user, blog=blog).first()

        if like_obj:
            like_obj.delete()
            return Response(
                {'message': 'Blog unliked'},
                status=status.HTTP_200_OK
            )

        Like.objects.create(user=user, blog=blog)
        return Response(
            {'message': 'Blog liked'},
            status=status.HTTP_201_CREATED
        )


# class CommentViewSet(viewsets.ModelViewSet):
#     queryset = Comment.objects.all()
#     serializer_class = CommentSerializer
#     permission_classes = [permissions.IsAuthenticated]

#     def get_queryset(self):
#         blog_id = self.kwargs.get('blog_id')
#         return Comment.objects.filter(
#             blog_id=blog_id
#         ).order_by('-created_at')

#     def perform_create(self, serializer):
#         blog_id = self.kwargs.get('blog_id')
#         blog = get_object_or_404(Blog, id=blog_id)
#         serializer.save(user=self.request.user, blog=blog)

class CommentViewSet(viewsets.ModelViewSet):
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        queryset = Comment.objects.all().order_by('-created_at')

        blog_id = self.request.query_params.get('blog')
        if blog_id:
            queryset = queryset.filter(blog_id=blog_id)

        return queryset

    def perform_create(self, serializer):
        blog_id = self.request.data.get('blog')
        blog = get_object_or_404(Blog, id=blog_id)

        serializer.save(
            user=self.request.user,
            blog=blog
        )

