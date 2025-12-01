# core/models.py
from django.db import models

class Parent(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return f"Parent({self.name})"

class Child(models.Model):
    parent = models.ForeignKey(Parent, on_delete=models.CASCADE)
    created_by = models.CharField(max_length=100, default="signal")
    note = models.TextField(blank=True, default="")

    def __str__(self):
        return f"Child(parent={self.parent_id}, created_by={self.created_by})"
