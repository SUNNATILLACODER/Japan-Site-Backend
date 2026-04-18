from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Service
from .serializers import ServiceSerializer


class ServiceGetApiView(APIView):
    serializer_class = ServiceSerializer

    def get(self, request, pk=None):
        if pk:
            try:
                service = Service.objects.get(pk=pk)
            except Service.DoesNotExist:
                return Response(
                    {'message': 'service not found with this id'},
                    status=status.HTTP_404_NOT_FOUND,
                )
            serializer = self.serializer_class(service, context={'request': request})
            return Response(serializer.data, status=status.HTTP_200_OK)

        all_services = Service.objects.all().order_by('-created_at')
        serializer = self.serializer_class(all_services, context={'request': request}, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

