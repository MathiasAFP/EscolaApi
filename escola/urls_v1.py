from rest_framework.routers import DefaultRouter

from .views import CursoViewSet, EstudanteViewSet, MatriculaViewSet

router = DefaultRouter()
router.register("estudantes", EstudanteViewSet, basename="estudantes")
router.register("cursos", CursoViewSet, basename="cursos")
router.register("matriculas", MatriculaViewSet, basename="matriculas")

urlpatterns = router.urls
