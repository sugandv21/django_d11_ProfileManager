from django.db import models
from django.contrib.auth.models import User
from django.templatetags.static import static  

def avatar_upload_path(instance, filename):
    return f'avatars/user_{instance.user.id}/{filename}'

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(blank=True)
    avatar = models.ImageField(upload_to=avatar_upload_path, blank=True, null=True)

    def __str__(self):
        return f"{self.user.username}'s profile"

    @property
    def avatar_url(self):
        if self.avatar:   # user uploaded an avatar
            return self.avatar.url
        return static('profiles/images/user.webp')   # ✅ use Django static
