from django.db import models

class Feature(models.Model):
    name= models.CharField(max_length=50)
    details=models.CharField(max_length=500)
    
