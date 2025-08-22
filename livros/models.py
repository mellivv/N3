from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone

class Livro(models.Model):
    nome = models.CharField(max_length=255)
    autor = models.CharField(max_length=255)
    ano_publicacao = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(timezone.now().year)])
    sinopse = models.TextField()

