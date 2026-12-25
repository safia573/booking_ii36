from rest_framework import permissions


class CheckRolePermission(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.user.role == 'client':
            return False
        elif request.user.role == 'owner':
            return True
        return False


class CheckOwner(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.owner == request.user


class CheckBooking(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.user.role == 'client':
            return True
        elif request.user.role == 'owner':
            return False
        return False