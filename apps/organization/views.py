from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Organization, OrganizationMembership, Role
from .serializers import OrganizationSerializer, OrganizationMembershipSerializer
from .permissions import IsOrgAdminOrOwner

# Create your views here.


class OrganizationViewSet(viewsets.ModelViewSet):

    serializer_class = OrganizationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        # user can only see his own organizations

        return Organization.objects.filter(memberships__user = self.request.user)

    def perform_create(self, serializer):

        org = serializer.save(owner = self.request.user)
 # Create creator To OWNER  automatically
        OrganizationMembership.objects.create(user = self.request.user, organization = org, role = Role.OWNER)


    @action(detail = True, methods = ['post'], permission_classes = [IsOrgAdminOrOwner])
    
    def invite_member(self, request, pk = None):
        
        org = self.get_object()
        self.check_object_permissions(request, org)  # Admin/Owner check

        user_id = request.data.get('user_id')
        role = request.data.get('role', Role.MEMBER)

        membership, created = OrganizationMembership.objects.get_or_create(user_id = user_id, organization = org, defaults = {'role': role})
      
        if not created:
            return Response({'detail': 'User already a member'}, status = 400)

        return Response(OrganizationMembershipSerializer(membership).data, status = 201)