from django.apps import AppConfig


class Service2Config(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'service2'

    def ready(self):
        from . import consumer
        consumer.consume()
