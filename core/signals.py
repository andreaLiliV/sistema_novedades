from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import Profile  # import relativo a la app

@receiver(post_save, sender=User)
def create_or_update_profile(sender, instance, created, **kwargs):
    if created:
        # User nuevo → crea su Profile con rol por defecto
        Profile.objects.create(user=instance)
    else:
        # User existente que se guardó → garantiza que tenga Profile
        Profile.objects.get_or_create(user=instance)