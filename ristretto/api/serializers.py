from rest_framework import serializers
from ristretto.models import (
    Cliente, 
    Evento, 
    Duracao, 
    Categoria, 
    Canal,
    Servico_Adicional, 
    Social, 
    Corporativo, 
    Bebidas
)


class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = [
            'Email',
            'nome',
            'telefone',
            'data_envio'
        ]


class DuracaoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Duracao
        fields = [
            'ID_Duracao',
            'duracao',
            'data_inicio',
            'data_termino',
            'hora_inicio',
            'hora_termino'
        ]

    # Vê se o termino é antes do inicio
    def validate(self, dados):
        inicio = dados.get('data_inicio', getattr(self.instance, 'data_inicio', None))
        termino = dados.get('data_termino', getattr(self.instance, 'data_termino', None))
        if inicio and termino and termino < inicio:
            raise serializers.ValidationError(
                'A data de término não pode ser anterior à data de início.'
            )
        return dados


class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = [
            'ID_Categoria', 
            'categoria'
        ]


class CanalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Canal
        fields = [
            'ID_Canal',
            'descoberta'
        ]


class ServicoAdicionalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Servico_Adicional
        fields = [
            'ID_Servico',
            'drip_station',
            'impressora'
        ]


class BebidasSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bebidas
        fields = [
            'ID_Bebidas',
            'bebidas'
        ]


class EventoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Evento
        fields = [
            'ID_Evento', 
            'endereco', 
            'num_convidados', 
            'mensagem',
            'observacao', 
            'FK_Servico', 
            'FK_Canal', 
            'FK_Duracao',
            'FK_Categoria', 
            'FK_Cliente'
        ]


class SocialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Social
        fields = [
            'ID_Social', 
            'tipo_evento', 
            'outro_evento',
            'bebida_alcoolica', 
            'FK_Evento'
        ]


class CorporativoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Corporativo
        fields = [
            'ID_Corporativo', 
            'tipo_evento', 
            'outro_evento',
            'estimativa_doses', 
            'mais_doses', 
            'copos_personalizados',
            'detalhes', 
            'FK_Evento', 
            'FK_Bebidas'
        ]