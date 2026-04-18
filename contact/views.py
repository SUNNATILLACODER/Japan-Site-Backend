import logging
from html import escape

from asgiref.sync import async_to_sync
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from drf_yasg.utils import swagger_auto_schema
from bot.data.config import CHANNELS
from bot.loader import bot
from .serializers import ContactSerializer

logger = logging.getLogger(__name__)


class ContactCreateApiView(APIView):
    serializer_class = ContactSerializer

    @swagger_auto_schema(
        request_body=ContactSerializer,
        responses={
            201: 'Contact successfully saved',
            400: 'Validation error',
        },
        operation_description="Create a new contact and send notification message"
    )
    def post(self, request):
        serializer = self.serializer_class(data=request.data)
        if not serializer.is_valid():
            return Response(data=serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        contact = serializer.save()
        try:
            async_to_sync(self.send_message)(serializer.validated_data)
        except Exception:
            logger.exception("Failed to send Telegram notification for contact id=%s", contact.pk)

        return Response(
            data={'message': 'Contact successfully saved'},
            status=status.HTTP_201_CREATED,
        )

    async def send_message(self, data):
        name = escape(str(data.get('name', '')))
        phone_number = escape(str(data.get('phone_number', '')))
        message = escape(str(data.get('message', '')))
        info = (
            "🛒 <b>New order</b>\n"
            f"👤 <b>Name:</b> {name}\n"
            f"📞 <b>Phone:</b> {phone_number}\n"
            f"✍️ <b>Message:</b> {message}\n"
        )
        await bot.send_message(chat_id=CHANNELS[0], text=info, parse_mode='HTML')
        await bot.session.close()

