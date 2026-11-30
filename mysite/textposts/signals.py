from django.db.models.signals import post_delete
from django.dispatch import receiver

from .models import MyAudio, Post, MyImage


@receiver(post_delete, sender=MyAudio)
def delete_file(sender, instance, **kwargs):
    if instance.audio:
        instance.audio.delete(save=False)

@receiver(post_delete, sender=Post)
def delete_file(sender, instance, **kwargs):
    if instance.image:
        instance.image.delete(save=False)

@receiver(post_delete, sender=MyImage)
def delete_file(sender, instance, **kwargs):
    if instance.image:
        instance.image.delete(save=False)