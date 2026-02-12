from django.urls import path, include
from .apis import SheetApiSet, LanguageApiSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'sheet', SheetApiSet, basename='sheet')
router.register(r'language', LanguageApiSet, basename='language')

urlpatterns = [
    path('', include(router.urls)),
]
