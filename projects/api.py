from .models import Project, ProjectCollaborator, Role
from rest_framework import viewsets
from .serializers import ProjectSerializer, ProjectCollaboratorSerializer, RoleCreateSerializer
from rest_framework.response import Response
from rest_framework.exceptions import PermissionDenied
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action
from .permissions import IsOwner
from .project_services.project_service import ProjectService, ProjectCollaboratorService
from django.db.models import Q
from .filters import ProjectFilter
from .pagination import ProjectPagination

class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.all()
    permission_classes = [IsAuthenticated, IsOwner]
    authentication_classes = [TokenAuthentication]
    serializer_class = ProjectSerializer
    filterset_class = ProjectFilter
    pagination_class = ProjectPagination
    def get_queryset(self):
        return Project.objects.filter(owner=self.request.user)

    
    def perform_create(self, serializer):
        serializer.instance = ProjectService.create(
            owner=self.request.user,
            data=serializer.validated_data,
        )

    

class ProjectCollaboratorViewSet(viewsets.ModelViewSet):
    queryset = ProjectCollaborator.objects.all()
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]
    serializer_class = ProjectCollaboratorSerializer
    def get_queryset(self):
        return ProjectCollaborator.objects.filter(
            Q(collaborator=self.request.user) | Q(project__owner=self.request.user)
        )
    
    def perform_create(self, serializer):
        data = serializer.validated_data.copy()
        project = data.pop('project')
        if project.owner != self.request.user:
            raise PermissionDenied('Solo el owner del proyecto puede agregar colaboradores.')

        serializer.instance = ProjectCollaboratorService.create(
            project=project,
            data=data,
        )





class RoleViewSet(viewsets.ModelViewSet):
    queryset = Role.objects.all()
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]
    serializer_class = RoleCreateSerializer

