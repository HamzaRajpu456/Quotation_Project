from rest_framework.permissions import BasePermission
from .models import OrganizationMembership, ROLE_HIERARCHY, Role


def get_org_role(user, organization):

    membership = OrganizationMembership.objects.filter(user = user, organization = organization).first()
    return membership.role if membership else None


def has_min_role(user_role, required_role):

    if user_role is None:
        return False

    return ROLE_HIERARCHY[user_role] >= ROLE_HIERARCHY[required_role]


class IsOrgMember(BasePermission):
    """only organization member (e.g Viewer)"""
    def has_object_permission(self, request, view, obj):
        
        role = get_org_role(request.user, obj)
        return role is not None


class IsOrgAdminOrOwner(BasePermission):
    """only Admin or Owner"""

    def has_object_permission(self, request, view, obj):
        
        role = get_org_role(request.user, obj)
        return has_min_role(role, Role.ADMIN)


class IsOrgOwner(BasePermission):
    """only Owner"""

    def has_object_permission(self, request, view, obj):
        
        role = get_org_role(request.user, obj)
        return has_min_role(role, Role.OWNER)