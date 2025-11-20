from django.db import models

class Aula(models.Model):
    titulo = models.CharField(max_length=200)
    decricao = models.TextField()
    
    def __str__(self):
        return self.titulo
    
class Aula(models.Model):
    curso = models.ForeignKey(curso, on_delete=.CASCADE, related_name='aulas')
    titulo = models.CharField(max_length=200)
    conteudo = models.TextField()
    
    def __str__(self):
        return f"{self.titulo} ({self.curso.titulo})"