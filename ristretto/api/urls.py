from rest_framework.routers import DefaultRouter
from api.views import (
    ClienteViewSet, 
    EventoViewSet, 
    DuracaoViewSet,
    CategoriaViewSet, 
    CanalViewSet, 
    ServicoAdicionalViewSet,
    SocialViewSet, 
    CorporativoViewSet, 
    BebidasViewSet,
)

app_name = 'api'

router = DefaultRouter(trailing_slash=False)

# O r'' (raw string) evita que barras invertidas sejam interpretadas como caracteres de escape
router.register(r'clientes', ClienteViewSet)
router.register(r'eventos', EventoViewSet)
router.register(r'duracoes', DuracaoViewSet)
router.register(r'categorias', CategoriaViewSet)
router.register(r'canais', CanalViewSet)
router.register(r'servicos', ServicoAdicionalViewSet)
router.register(r'sociais', SocialViewSet)
router.register(r'corporativos', CorporativoViewSet)
router.register(r'bebidas', BebidasViewSet)

urlpatterns = router.urls