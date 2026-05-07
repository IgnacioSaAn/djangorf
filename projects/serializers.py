from rest_framework import serializers
from .models import Project, ProjectCollaborator, Role
from accounts.models import Account

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = Account
        fields = ['email', 'username']

class ProjectSerializer(serializers.ModelSerializer):
    owner = UserSerializer(read_only=True)
    class Meta:
        model = Project
        fields = ['id', 'title', 'description', 'technology', 'difficulty', 'created_at', 'owner'] # '__all__' to include all fields
        read_only_fields = ['created_at']
    
    def validate_difficulty(self, value):
        if value < 1 or value > 5:
            raise serializers.ValidationError("La dificultad debe estar entre 1 y 5")
        return value

class RoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Role
        fields = ['id', 'name']

class ProjectCollaboratorSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjectCollaborator
        fields = ['id', 'project', 'collaborator', 'role', 'created_at']
        read_only_fields = ['created_at']

class RoleCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Role
        fields = ['id', 'name']