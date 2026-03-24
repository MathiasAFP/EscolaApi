from django.contrib import admin
from .models import Curso, Estudante, Matricula

admin.site.register(Estudante)
admin.site.register(Curso)
admin.site.register(Matricula)
