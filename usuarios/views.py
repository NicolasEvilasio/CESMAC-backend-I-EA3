from rest_framework import viewsets
from rest_framework.response import Response
from .models import Usuario
from .serializers import UsuarioSerializer


class UsuarioViewSet(viewsets.ModelViewSet):
    """
    ViewSet para gerenciar usuários.
    
    list: Retorna lista de usuários
    retrieve: Retorna um usuário específico
    create: Cria um novo usuário
    update: Atualiza um usuário
    destroy: Deleta um usuário
    """
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer

