from django.db.models.signals import post_delete
from django.dispatch import receiver

from .models import Documento


@receiver(post_delete, sender=Documento)
def deletar_arquivo(sender, instance, **kwargs):
    if instance.arquivo:
        instance.arquivo.delete(save=False)