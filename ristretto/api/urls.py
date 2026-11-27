from rest_framework.routers import DefaultRouter
from .views import ClienteViewSet

app_name = 'api'

router = DefaultRouter(trailing_slash=False)

router.register(r'clientes', ClienteViewSet)



urlpatterns = router.urls