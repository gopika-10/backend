from django.db import models

class Eventmodel(models.Model):
    name = models.CharField(max_length=100)
    date = models.DateTimeField()
    location = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to='event_images/', blank=True, null=True)
    organizer = models.CharField(max_length=100, blank=True, null=True)
    registration_open = models.BooleanField(default=True)

    def __str__(self):
        return self.name
