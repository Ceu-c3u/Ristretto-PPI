from rest_framework import serializers
from ristretto.models import Cliente


class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = [
            'Email', 
            'nome', 
            'telefone', 
            'data_envio'
        ]
