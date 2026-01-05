# from django.urls import path
# from rest_framework.routers import DefaultRouter
# from .views import BlogViewSet, CommentViewSet

# router = DefaultRouter()
# router.register(r'blogs', BlogViewSet, basename='blogs')

# urlpatterns = [
#     path(
#         'blogs/<int:blog_id>/comments/',
#         CommentViewSet.as_view({
#             'get': 'list',
#             'post': 'create'
#         }),
#         name='blog-comments'
#     ),
# ]

# urlpatterns += router.urls


from rest_framework.routers import DefaultRouter
from .views import BlogViewSet, CommentViewSet

router = DefaultRouter()
router.register(r'blogs', BlogViewSet, basename='blogs')
router.register(r'comments', CommentViewSet, basename='comments')

urlpatterns = router.urls
