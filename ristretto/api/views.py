from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from django.shortcuts import render
from rest_framework import viewsets, permissions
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
from api.serializers import (
    ClienteSerializer, 
    EventoSerializer, 
    DuracaoSerializer,
    CategoriaSerializer, 
    CanalSerializer, 
    ServicoAdicionalSerializer,
    SocialSerializer, 
    CorporativoSerializer, 
    BebidasSerializer
)

class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer
    permission_classes = [permissions.IsAdminUser]
    lookup_field = 'Email'
    # Deixa a URL ter . e @
    lookup_value_regex = '[^/]+'
    # Filtros e ordenações
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['nome', 'telefone']
    search_fields = ['nome', 'Email', 'telefone']
    ordering = ['-data_envio']
    ordering_fields = ['nome', 'data_envio']


class EventoViewSet(viewsets.ModelViewSet):
    queryset = Evento.objects.all()
    serializer_class = EventoSerializer
    permission_classes = [permissions.IsAdminUser]
    # Filtros e ordenações
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['FK_Cliente', 'num_convidados']
    search_fields = ['endereco', 'mensagem', 'observacao']
    ordering = ['-ID_Evento']
    ordering_fields = ['ID_Evento', 'num_convidados']


class DuracaoViewSet(viewsets.ModelViewSet):
    queryset = Duracao.objects.all()
    serializer_class = DuracaoSerializer
    permission_classes = [permissions.IsAdminUser]
    # Filtros e ordenações
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['duracao', 'data_inicio']
    ordering = ['-data_inicio']
    ordering_fields = ['data_inicio', 'data_termino']


class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer
    permission_classes = [permissions.IsAdminUser]


class CanalViewSet(viewsets.ModelViewSet):
    queryset = Canal.objects.all()
    serializer_class = CanalSerializer
    permission_classes = [permissions.IsAdminUser]


class ServicoAdicionalViewSet(viewsets.ModelViewSet):
    queryset = Servico_Adicional.objects.all()
    serializer_class = ServicoAdicionalSerializer
    permission_classes = [permissions.IsAdminUser]


class SocialViewSet(viewsets.ModelViewSet):
    queryset = Social.objects.all()
    serializer_class = SocialSerializer
    permission_classes = [permissions.IsAdminUser]


class CorporativoViewSet(viewsets.ModelViewSet):
    queryset = Corporativo.objects.all()
    serializer_class = CorporativoSerializer
    permission_classes = [permissions.IsAdminUser]


class BebidasViewSet(viewsets.ModelViewSet):
    queryset = Bebidas.objects.all()
    serializer_class = BebidasSerializer
    permission_classes = [permissions.IsAdminUser]