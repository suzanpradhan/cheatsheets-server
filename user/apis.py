from rest_framework import generics, viewsets
from rest_framework.decorators import action
from rest_framework.filters import SearchFilter
from rest_framework.permissions import IsAdminUser, IsAuthenticated
from rest_framework.response import Response

from user.models import Profile, User

from rest_framework_simplejwt.views import TokenObtainPairView

from .serializers import (
    AdminTokenObtainPairSerializer,
    ProfileSerializer,
    RegisterUserSerializer,
    UserSerializer,
)

class ProfileViewSet(viewsets.ModelViewSet):
    """
    Model View Set for Profile Model
    """

    serializer_class = ProfileSerializer
    queryset = Profile.objects.filter()
    lookup_field = "id"
    permission_classes = [IsAuthenticated]
    http_method_names = ("get", "post", "patch", "delete")
    filter_backends = (SearchFilter,)
    search_fields = ("full_name", "secondary_email")

    @action(detail=False, methods=["get"], permission_classes=[IsAuthenticated])
    def me(self, request):
        instance = self.request.user
        serializer = UserSerializer(instance)
        return Response(serializer.data)

    @action(
        detail=False,
        methods=["patch"],
        permission_classes=[IsAuthenticated],
        serializer_class=ProfileSerializer,
    )
    def me_update(self, request):
        instance = self.request.user

        if instance.profile:
            serializer = ProfileSerializer(
                instance.profile, data=request.data, partial=True
            )
            serializer.is_valid(raise_exception=True)
            serializer.save()
        else:
            instance.profile = Profile.objects.create(**request.data)
            serializer = ProfileSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            profile = serializer.save()
            instance.profile = profile
            instance.save()

        return Response(serializer.data)

class RegisterUser(generics.CreateAPIView):

    serializer_class = RegisterUserSerializer
    permission_classes = []

    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)
    

class AdminTokenObtainPairView(TokenObtainPairView):
    serializer_class = AdminTokenObtainPairSerializer