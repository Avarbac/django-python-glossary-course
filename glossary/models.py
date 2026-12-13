from django.db import models


class Topic(models.Model):
    name = models.CharField(max_length=80)


class Term(models.Model):
    term = models.CharField(max_length=100)
    definition = models.TextField()
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
