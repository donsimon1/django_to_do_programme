from django.db import models


class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    duration = models.PositiveIntegerField(help_text="Duration in weeks")
    instructor = models.CharField(max_length=100)

    def __str__(self):
        return self.title
