from django.contrib.auth.models import AbstractUser
from django.db import models


def user_profile_pic_path(instance, filename):
    """Each user gets their own folder: media/profile_pics/user_<id>/"""
    ext = filename.rsplit('.', 1)[-1].lower()
    return f'profile_pics/user_{instance.pk}/profile.{ext}'


class CustomUser(AbstractUser):
    """
    Extended user model.
    profile_picture path is stored in DB (metadata).
    Each user has their own subfolder.
    """
    profile_picture = models.ImageField(
        upload_to=user_profile_pic_path,
        null=True,
        blank=True,
        verbose_name='Profile Picture'
    )

    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'

    def __str__(self):
        return self.username

    def get_display_name(self):
        return self.first_name or self.username

    def has_profile_picture(self):
        return bool(self.profile_picture)
