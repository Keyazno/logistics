from rest_framework.permissions import BasePermission
from .models import UserProfile
from supabase_client import supabase
import jwt

class IsDriver(BasePermission):
    def has_permission(self, request, view):
        token = request.headers.get("Authorization", "").replace("Bearer ", "")
        if not token:
            return False
        
        # Decode the Supabase token (you can use PyJWT)
        decoded = jwt.decode(token, options={"verify_signature": False})
        user_id = decoded.get("sub")

        try:
            profile = UserProfile.objects.get(supabase_user_id=user_id)
            return profile.role == "driver"
        except UserProfile.DoesNotExist:
            return False
class IsCustomer(BasePermission):
    def has_permission(self, request, view):
        token = request.headers.get("Authorization", "").replace("Bearer ", "")
        if not token:
            return False
        
        # Decode the Supabase token (you can use PyJWT)
        decoded = jwt.decode(token, options={"verify_signature": False})
        user_id = decoded.get("sub")

        try:
            profile = UserProfile.objects.get(supabase_user_id=user_id)
            return profile.role == "customer"
        except UserProfile.DoesNotExist:
            return False