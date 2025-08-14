from django.db import models
import string
import random

def generate_code():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=6))

class ShortURL(models.Model):
    Long_url = models.URLField()
    Short_code = models.CharField(max_length=10, unique=True)

    def save(self, *args, **kwargs):
        if not self.short_code:
            self.short_code = generate_code()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.Short_code