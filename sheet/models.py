from django.db import models

class Language(models.Model):
    name = models.CharField(max_length=255)
    
    def __str__(self):
        return self.name

class Sheet(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    code_snippet = models.TextField()
    language = models.ForeignKey(Language, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title


