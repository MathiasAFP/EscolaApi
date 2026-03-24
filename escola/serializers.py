from datetime import date

from rest_framework import serializers

from .models import Curso, Estudante, Matricula


class EstudanteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Estudante
        fields = "__all__"

    def validate_cpf(self, value):
        if not value.isdigit() or len(value) != 11:
            raise serializers.ValidationError("CPF deve ter 11 digitos numericos.")
        return value

    def validate_rg(self, value):
        if not value.isdigit() or len(value) != 9:
            raise serializers.ValidationError("RG deve ter 9 digitos numericos.")
        return value

    def validate_data_nascimento(self, value):
        idade = (date.today() - value).days // 365
        if idade < 16:
            raise serializers.ValidationError("Estudante deve ter no minimo 16 anos.")
        return value


class EstudanteV2Serializer(EstudanteSerializer):
    idade = serializers.SerializerMethodField()

    class Meta(EstudanteSerializer.Meta):
        fields = ("id", "nome", "cpf", "rg", "data_nascimento", "idade")

    def get_idade(self, obj):
        return (date.today() - obj.data_nascimento).days // 365


class CursoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Curso
        fields = "__all__"


class MatriculaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Matricula
        fields = "__all__"

    def validate(self, attrs):
        estudante = attrs.get("estudante")
        curso = attrs.get("curso")
        instance = getattr(self, "instance", None)
        queryset = Matricula.objects.filter(estudante=estudante, curso=curso)
        if instance:
            queryset = queryset.exclude(pk=instance.pk)
        if queryset.exists():
            raise serializers.ValidationError("Este estudante ja esta matriculado neste curso.")
        return attrs
