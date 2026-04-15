from rest_framework import permissions

class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Custom permission to only allow owners of an object to edit it.
    """

    def has_object_permission(self, request, view, obj):

        # read only for safe methods, get head and options
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # write only to the owner of the object.
        return obj.owner == request.user