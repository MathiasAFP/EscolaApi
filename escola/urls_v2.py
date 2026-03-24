from rest_framework.routers import DefaultRouter

from .views import CursoViewSet, EstudanteV2ViewSet, MatriculaViewSet

router = DefaultRouter()
router.register("estudantes", EstudanteV2ViewSet, basename="estudantes-v2")
router.register("cursos", CursoViewSet, basename="cursos-v2")
router.register("matriculas", MatriculaViewSet, basename="matriculas-v2")

urlpatterns = router.urls
