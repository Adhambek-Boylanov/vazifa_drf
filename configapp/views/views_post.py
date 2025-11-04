from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from drf_yasg.utils import swagger_auto_schema
from rest_framework.response import Response
from rest_framework import status, generics
from ..serializers import PostSerializer
from ..permissions import IsAdmin
from django_filters.rest_framework import DjangoFilterBackend
from ..models import Post
from ..permissions import IsAuthorOrReadOnly

class PostAPI(APIView):
    permission_classes = [IsAuthenticated]
    @swagger_auto_schema(request_body=PostSerializer)
    def post(self,request):
        user = request.user
        serializer = PostSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(author = user)
        return Response(serializer.data,status=status.HTTP_201_CREATED)

class PostListFilterAPI(generics.ListAPIView):
    queryset = Post.objects.all().order_by('-created_at')
    serializer_class = PostSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['author', 'title']

class PostDestroyUpdateAPI(generics.RetrieveUpdateDestroyAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [IsAuthorOrReadOnly]






