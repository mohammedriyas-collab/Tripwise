from rest_framework.permissions  import BasePermission



class OwnerOnly(BasePermission):

    def has_object_permission(self, request, view, obj):

        return request.user == obj.created_by







    # def has_permission(self, request, view):
    #     return super().has_permission(request, view)

    # def has_object_permission(self, request, view, obj):
    #     return super().has_object_permission(request, view, obj)


    """
    It looks at the permission_classes defined in your view.

For each permission class, it calls the method has_object_permission(request, view, obj).

If any permission check fails, DRF automatically raises a PermissionDenied (HTTP 403) error.

This ensures that only authorized users can access or modify that particular object
    """

# this are custom perminstions from drf_permitios.py
  #override  
    # def has_permission(self, request, view):
    #     return super().has_permission(request, view)

    # def has_object_permission(self, request, view, obj):
    #     return super().has_object_permission(request, view, obj)
