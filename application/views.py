from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import AllowAny,IsAuthenticated
from rest_framework.generics import CreateAPIView
from .models import Post,Comment
from .serializers import PostSerializer,CommentSerializer,RegisterSerializer
from .permissions import IsOwnerOrAdmin

class PostViewSet(ModelViewSet):
    queryset=Post.objects.all()
    serializer_class=PostSerializer

    def get_permissions(self):
        if self.action in ['list','retrieve']:
            return [AllowAny()]
        
        if self.action == 'create':
            return [IsAuthenticated()]
        
        return [IsOwnerOrAdmin()]
    
    def perform_create(self,serializer):
        serializer.save(author=self.request.user)

class CommentViewSet(ModelViewSet):
    queryset=Comment.objects.all()
    serializer_class=CommentSerializer
    permission_classes = [IsAuthenticated,IsOwnerOrAdmin]

    def perform_create(self,serializer):
        serializer.save(user=self.request.user)

class RegisterView(CreateAPIView):
    
    serializer_class=RegisterSerializer
    permission_classes=[AllowAny]