from django.db import models
from django.contrib.auth.models import User

class Blog_Title(models.Model):
    text = models.CharField(max_length=200)
    date_added = models.DateTimeField(auto_now_add=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)

    class Meta:
        verbose_name_plural = 'Blog Titles'

    def __str__(self):
        """Return a string representation of the model."""
        return self.text

class Post(models.Model):
    blog = models.ForeignKey(Blog_Title, on_delete=models.CASCADE)
    text = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """Return a simple string representing the entry"""
        if len(self.text) <= 50:
            return self.text
        else:
            return f"{self.text[:50]}..."