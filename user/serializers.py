import copy

from drf_writable_nested import WritableNestedModelSerializer
from rest_framework import serializers

from user.models import Profile, User
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer


class ProfileSerializer(serializers.ModelSerializer):
    """
    Serializer for Profile
    """

    class Meta:
        """
        Meta Class
        """

        model = Profile
        fields = "__all__"


class UserSerializer(WritableNestedModelSerializer):
    """
    Common Serializer for User
    """

    password = serializers.CharField(write_only=True)
    profile = ProfileSerializer()

    class Meta:
        """
        Meta Class
        """

        model = User
        fields = (
            "id",
            "email",
            "is_staff",
            "profile",
            "password",
        )

    def create(self, validated_data: dict):
        profile = None
        if "profile" in validated_data:
            profile = validated_data.pop("profile")
        user = User.objects.create_user(**validated_data)
        if profile:
            user.profile = Profile.objects.create(**profile)
            user.save()
        return user

    def update(self, instance: User, validated_data: dict):
        profile = None
        if "profile" in validated_data:
            profile = validated_data.pop("profile")
        if instance.profile:
            serializer = ProfileSerializer(instance.profile, data=profile, partial=True)
            serializer.is_valid(raise_exception=True)
            serializer.save()
        else:
            instance.profile = Profile.objects.create(**profile)
            instance.save()
        return instance

class RegisterUserSerializer(UserSerializer):

    class Meta:
        """
        Meta Class
        """

        model = UserSerializer.Meta.model

        fields = tuple(
            set(copy.deepcopy(UserSerializer.Meta.fields))
            - set(
                [
                    "id",
                    "is_staff",
                ]
            )
        )

    def create(self, validated_data: dict):
        user: User = super().create(validated_data)
        user.is_staff = False
        user.save()
        return user


class AdminTokenObtainPairSerializer(TokenObtainPairSerializer):
    def validate(self, attrs):
        data = super().validate(attrs)

        if not self.user.is_staff:
            raise serializers.ValidationError(
                {"detail": "You do not have admin privileges to access this resource."}
            )

        return data