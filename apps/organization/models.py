from django.db import models
from django.conf import settings
import uuid

# Create your models here.

class Organization(models.Model):
    id = models.UUIDField(primary_key = True, default = uuid.uuid4)
    name = models.CharField(max_length = 255)
    slug = models.SlugField(unique = True)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.CASCADE, related_name = 'owned_organizations')
    created_at = models.DateTimeField(auto_now_add = True)

    def __str__(self):
        return self.name


class Role(models.TextChoices):

    OWNER = 'OWNER', 'Owner'
    ADMIN = 'ADMIN', 'Admin'
    MEMBER = 'MEMBER', 'Member'
    VIEWER = 'VIEWER', 'Viewer'


# Role hierarchy:

ROLE_HIERARCHY = {
    Role.OWNER: 4,
    Role.ADMIN: 3,
    Role.MEMBER: 2,
    Role.VIEWER: 1,
}


class OrganizationMembership(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.CASCADE)
    organization = models.ForeignKey(Organization, on_delete = models.CASCADE, related_name = 'memberships')
    role = models.CharField(max_length = 20, choices = Role.choices, default = Role.MEMBER)
    joined_at = models.DateTimeField(auto_now_add = True)

    class Meta:
        unique_together = ('user', 'organization')

    def __str__(self):
        return f"{self.user.username} - {self.organization.name} ({self.role})"
    
    