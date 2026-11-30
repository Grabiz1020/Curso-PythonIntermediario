from django.apps import AppConfig

class TextpostsConfig(AppConfig):
    name = 'textposts'
    def ready(self):
        import textposts.signals