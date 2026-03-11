from rest_framework.routers import DefaultRouter
from django.urls import path
from .views import PostViewSet,CommentViewSet,RegisterView

router=DefaultRouter()
router.register('posts',PostViewSet)
router.register('comments',CommentViewSet)

urlpatterns=[
    path('register/',RegisterView.as_view())
]

urlpatterns += router.urls