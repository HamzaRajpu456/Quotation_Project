from django.db import models
from django.conf import settings
import uuid
from apps.organization.models import Organization, Role

# create your model here:

class Workspace(models.Model):
    id = models.UUIDField(primary_key = True, default = uuid.uuid4)
    name = models.CharField(max_length = 255)
    organization = models.ForeignKey(Organization, on_delete = models.CASCADE, related_name = 'workspaces')
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.CASCADE)
    created_at = models.DateTimeField(auto_now_add = True)

    def __str__(self):
        return f"{self.name} ({self.organization.name})"


class WorkspaceMembership(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.CASCADE)
    workspace = models.ForeignKey(Workspace, on_delete = models.CASCADE, related_name = 'memberships')
    role = models.CharField(max_length = 20, choices = Role.choices, default = Role.MEMBER)
    joined_at = models.DateTimeField(auto_now_add = True)

    class Meta:
        unique_together = ('user', 'workspace')

    def __str__(self):
        return f"{self.user.username} - {self.workspace.name} ({self.role})"