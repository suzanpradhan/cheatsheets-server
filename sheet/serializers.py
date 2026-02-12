from rest_framework import serializers
from .models import Sheet, Language
from config.fields import ZenModelSerializeCharField
from drf_writable_nested import WritableNestedModelSerializer

class LanguageSerializer(serializers.ModelSerializer):
    """
    Serializer for Language
    """
    class Meta:
        model = Language
        fields = "__all__"

class SheetSerializer(WritableNestedModelSerializer):
    """
    Serializer for Sheet
    """
    
    language = ZenModelSerializeCharField(model=Language, serializer=LanguageSerializer, filter_by="name")

    class Meta:
        model = Sheet
        fields = "__all__"
