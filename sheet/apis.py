from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .serializers import SheetSerializer, LanguageSerializer
from .models import Sheet, Language
from .filters import SheetFilter

class SheetApiSet(viewsets.ModelViewSet):
    serializer_class = SheetSerializer
    queryset = Sheet.objects.all()
    permission_classes = []
    filterset_class = SheetFilter
    http_method_names = ("get", "post", "put", "delete")
    search_fields = ["title", "description"]
    ordering_fields = ["created_at", "updated_at"]
    ordering = ["-created_at"]
    
    
class LanguageApiSet(viewsets.ModelViewSet):
    serializer_class = LanguageSerializer
    queryset = Language.objects.all()
    permission_classes = []
    http_method_names = ("get", )
    lookup_field = "name"