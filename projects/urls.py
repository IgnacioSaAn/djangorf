from rest_framework import routers
from .api import ProjectViewSet, ProjectCollaboratorViewSet, RoleViewSet

router = routers.DefaultRouter()
router.register(r'api/projects', ProjectViewSet, 'projects')
router.register(r'api/project-collaborators', ProjectCollaboratorViewSet, 'project-collaborators')
router.register(r'api/roles', RoleViewSet, 'roles')
urlpatterns = router.urls