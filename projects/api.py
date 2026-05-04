from .models import Project
from rest_framework import viewsets, permissions
from .serializers import ProjectSerializer
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated
from .permissions import IsOwner
from .project_services.project_service import ProjectService
class ProjectViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated, IsOwner]
    authentication_classes = [TokenAuthentication]
    serializer_class = ProjectSerializer

    def get_queryset(self):
        return Project.objects.filter(owner=self.request.user)

    
    def perform_create(self, serializer):
        ProjectService.create(owner=self.request.user, data=serializer.validated_data)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
