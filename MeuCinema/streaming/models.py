from django.db import models

# Create your models here.

class Diretor (models.Model):
    nome = models.CharField(max_length=150)
    nacionalidade = models.CharField(max_length=150)
    def __str__(self):
        return self.nome

class Atores(models.Model):
    nome = models.CharField(max_length=150)
    data_nascimento = models.DateField(blank=True, null=True)
    def __str__(self):
        return self.nome

class Filme(models.Model):
    nome = models.CharField(max_length=255)
    sinopse = models.TextField(blank=True, null=True)
    ano_lancado = models.IntegerField(blank=True, null=True)
    diretor = models.ForeignKey(Diretor, on_delete=models.SET_NULL, blank=True, null=True)
    atores = models.ManyToManyField(Atores, blank=True, null=True)

    def __str__(self):
        return self.nome
