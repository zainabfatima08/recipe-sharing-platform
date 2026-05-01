from django.db import models
from django.contrib.auth.models import User

#--------------- PROFILE MODEL ------------------

class Profile(models.Model):
    user          = models.OneToOneField(User, on_delete = models.CASCADE)
    bio           = models.TextField(blank = True)
    profile_image = models.ImageField(upload_to = "profiles/", default = "default.png")

    def __str__(self):
        return self.user.username
