from django.db import models

# Create your models here.

class Subject(models.Model):
    name = models.CharField(max_length=100)
    img = models.ImageField(upload_to='subjects/', blank=True, null=True)

    def __str__(self):
        return self.name
    
class Topic(models.Model):
    subject = models.ForeignKey(Subject,related_name='topics' ,on_delete=models.CASCADE)
    name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.subject.name} - {self.name}"

class Notes(models.Model):
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    drawing = models.ImageField( upload_to='drawings/', blank=True,null=True)

    def __str__(self):
        return self.title