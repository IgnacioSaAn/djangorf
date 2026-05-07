from utils.helpers.email_helpers import send_email
from projects.models import Project, ProjectCollaborator
class ProjectService:

    @staticmethod
    def create(owner,data):
        project = Project.objects.create(owner=owner,**data)
        if project:
            body = f"<DOCTYPE html><html><body><h1>El proyecto {project.title} ha sido creado correctamente.</h1></body></html>"
            send_email(
                subject="Nuevo proyecto creado",
                body=body,
                to=[project.owner.email]
            )
            return project
        return None
### cuando se llama un metodo dentro de otro metodo de un mismo service se puede usar el @classmethod que seria algo asi:
"""
    @classmethod
    def create2(cls,owner,data):
        project = Project.objects.create(owner=owner,**data)
        if project:
            return project
        return None

    @classmethod
    def create_with_mail(cls,owner,data):
        project = cls.create2(owner,data)
        if project:
            body = f"<DOCTYPE html><html><body><h1>El proyecto {project.title} ha sido creado correctamente.</h1></body></html>"
            send_email(
                subject="Nuevo proyecto creado",
                body=body,
                to=[project.owner.email]
            )
            return project
        return None
"""
class ProjectCollaboratorService:
    @staticmethod
    def create(project,data):
        project_collaborator = ProjectCollaborator.objects.create(project=project,**data)
        if project_collaborator:
            return project_collaborator
        return None