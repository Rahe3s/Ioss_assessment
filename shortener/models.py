from django.db import models
import string
import random

def generate_unique_short_code():
    """
    Generate a unique 6-character short code.
    Retry if a collision occurs.
    """
    while True:
        code = ''.join(random.choices(string.ascii_letters + string.digits, k=6))
        if not ShortURL.objects.filter(short_code=code).exists():
            return code

class ShortURL(models.Model):
    original_url = models.URLField(unique=True)  # Ensure no duplicate URLs
    short_code = models.CharField(max_length=10, unique=True, default=generate_unique_short_code)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.short_code} -> {self.original_url}"
