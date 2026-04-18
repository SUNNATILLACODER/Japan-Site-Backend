from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Video
from .serializers import VideoSerializer


class VideoGetApiView(APIView):
    serializer_class = VideoSerializer

    def get(self, request):
        videos = Video.objects.all().order_by('-created_at')
        serializer = self.serializer_class(videos, context={'request': request}, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

