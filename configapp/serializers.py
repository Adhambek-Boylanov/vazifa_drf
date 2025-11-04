from .models import Post
from rest_framework import serializers
class PostSerializer(serializers.ModelSerializer):
    author = serializers.CharField(source='author.email', read_only=True)

    class Meta:
        model = Post
        fields = "__all__"
        read_only_fields = ["created_at","updated_at"]

class SendSmsSerializer(serializers.Serializer):
    email = serializers.EmailField()

class VerifySerializer(serializers.Serializer):
    email = serializers.EmailField()
    verify_kod =serializers.CharField()