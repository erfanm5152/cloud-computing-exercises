from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from django.views.generic import TemplateView
from django.core import serializers
from .models import User
from .forms import *
from storages.backends.s3boto3 import S3Boto3Storage
import pika
from django.conf import settings


def get_client_ip(request):
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip


class RabbitMQProducer:
    def __init__(self):
        self.connection = pika.BlockingConnection(
            pika.URLParameters(settings.RABBITMQ_URL)
        )
        self.channel = self.connection.channel()

    def send_message(self, message):
        self.channel.queue_declare(queue='mq')
        self.channel.basic_publish(exchange='', routing_key='mq', body=message)
        self.connection.close()


class Register(APIView):
    def get(self, request):
        return render(request, 'register.html', {'form': RegisterForm()}, status=status.HTTP_200_OK)

    def post(self, request):
        form = RegisterForm(request.POST, request.FILES)
        request_data = dict(request.data)
        if form.is_valid():
            email = request_data['email'][0]
            last_name = request_data['last_name'][0]
            national_ID = request_data['national_ID'][0]
            ip = get_client_ip(request)
            try:
                id = User.objects.last().id + 1
            except AttributeError:
                id = 1
            s3 = S3Boto3Storage()
            image1 = s3.url(s3.save(f'{id}-1.jpg', request.FILES['image1']))
            image2 = s3.url(s3.save(f'{id}-2.jpg', request.FILES['image2']))
            user = User(email=email, last_name=last_name, national_ID=national_ID, ip=ip, image1=image1, image2=image2)
            user.save()
            producer = RabbitMQProducer()
            producer.send_message(f'{id}')
            return Response({'message': f'your username: {id} and your authentication request has been registered.'},
                            status=status.HTTP_200_OK)
        else:
            form = RegisterForm()
            return render(request, 'register.html', {'form': form}, status=status.HTTP_422_UNPROCESSABLE_ENTITY)


class Check(APIView):
    def get(self, request):
        return render(request, 'check.html', {'form': CheckForm()}, status=status.HTTP_200_OK)

    def post(self, request):
        form = CheckForm(request.POST, request.FILES)
        request_data = dict(request.data)
        if form.is_valid():
            national_ID = request_data['national_ID'][0]
            ip = None
            state = None
            records = User.objects.values('national_ID', 'ip', 'state')
            for record in records:
                if record['national_ID'] == national_ID:
                    ip = record['ip']
                    state = record['state']
            if ip is None:
                return Response({'message': f'national id= {national_ID} does not exist.'},
                                status=status.HTTP_422_UNPROCESSABLE_ENTITY)
            if ip != get_client_ip(request):
                return Response({'message': 'illegal access'}, status=status.HTTP_403_FORBIDDEN)

            return Response({'message': f'state: {state}'}, status=status.HTTP_200_OK)
        else:
            form = CheckForm()
            return render(request, 'check.html', {'form': form}, status=status.HTTP_422_UNPROCESSABLE_ENTITY)


class Index(TemplateView):
    def get(self, request):
        return render(request, template_name='index.html')
