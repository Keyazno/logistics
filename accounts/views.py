from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import RegisterSerializer, UserProfileSerializer
from .models import UserProfile
from supabase_client import supabase

class RegisterView(APIView):
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            data = serializer.validated_data
            email = data['email']
            password = data['password']
            full_name = data['full_name']
            role = data['role']

            try:
                # Create user in Supabase Auth
                response = supabase.auth.sign_up({
                    "email": email,
                    "password": password,
                })

                user = response.user
                supabase_id = user.id if user else None

                if not supabase_id:
                    return Response({"error": "Failed to create user in Supabase"}, status=status.HTTP_400_BAD_REQUEST)

                # Save user in Django DB
                profile = UserProfile.objects.create(
                    supabase_id=supabase_id,
                    full_name=full_name,
                    email=email,
                    role=role,
                )

                return Response({
                    "message": "User registered successfully",
                    "data": UserProfileSerializer(profile).data
                }, status=status.HTTP_201_CREATED)

            except Exception as e:
                return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UserProfileView(APIView):
    def get(self, request, supabase_id):
        try:
            user = UserProfile.objects.get(supabase_id=supabase_id)
            return Response(UserProfileSerializer(user).data)
        except UserProfile.DoesNotExist:
            return Response({"error": "User not found"}, status=status.HTTP_404_NOT_FOUND)
