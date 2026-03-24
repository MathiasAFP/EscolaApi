from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Curso, Estudante, Matricula
from .serializers import (
    CursoSerializer,
    EstudanteSerializer,
    EstudanteV2Serializer,
    MatriculaSerializer,
)


class EstudanteViewSet(viewsets.ModelViewSet):
    queryset = Estudante.objects.all()
    serializer_class = EstudanteSerializer
    search_fields = ["nome", "cpf", "rg"]
    ordering_fields = ["nome", "data_nascimento", "id"]
    ordering = ["id"]

    @action(detail=True, methods=["get"], url_path="matriculas")
    def matriculas_por_estudante(self, request, pk=None):
        matriculas = Matricula.objects.filter(estudante_id=pk)
        serializer = MatriculaSerializer(matriculas, many=True)
        return Response(serializer.data)


class EstudanteV2ViewSet(EstudanteViewSet):
    serializer_class = EstudanteV2Serializer


class CursoViewSet(viewsets.ModelViewSet):
    queryset = Curso.objects.all()
    serializer_class = CursoSerializer
    search_fields = ["descricao", "codigo_curso"]
    ordering_fields = ["descricao", "codigo_curso", "id"]
    ordering = ["id"]

    @action(detail=True, methods=["get"], url_path="matriculas")
    def matriculas_por_curso(self, request, pk=None):
        matriculas = Matricula.objects.filter(curso_id=pk)
        serializer = MatriculaSerializer(matriculas, many=True)
        return Response(serializer.data)


class MatriculaViewSet(viewsets.ModelViewSet):
    queryset = Matricula.objects.select_related("estudante", "curso").all()
    serializer_class = MatriculaSerializer
    search_fields = ["estudante__nome", "curso__descricao"]
    ordering_fields = ["id", "periodo", "estudante__nome", "curso__descricao"]
    ordering = ["id"]
from django.shortcuts import render

# Create your views here.
