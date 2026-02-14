from django.db import models

# Create your models here.
class livre(models.Model):
    id = models.AutoField(primary_key=True)
    titre = models.CharField(max_length=200)
    auteur = models.CharField(max_length=200)
    isbn = models.CharField(max_length=13, unique=True)

class Emprunt(models.Model):
    id = models.AutoField(primary_key=True)
    livre = models.ForeignKey(livre, on_delete=models.CASCADE)
    dateEmprunt = models.DateField()
    dateRetour = models.DateField()