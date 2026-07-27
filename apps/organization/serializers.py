from rest_framework import serializers
from .models import Organization, OrganizationMembership

class OrganizationSerializer(serializers.ModelSerializer):

    class Meta:

        model = Organization
        fields = ['id', 'name', 'slug', 'owner', 'created_at']
        read_only_fields = ['owner']



class OrganizationMembershipSerializer(serializers.ModelSerializer):

    username = serializers.CharField(source = 'user.username', read_only = True)

    class Meta:
        
        model = OrganizationMembership
        fields = ['id', 'user', 'username', 'organization', 'role', 'joined_at']