from django.db.models import Model
from django.utils.translation import gettext_lazy as _
from rest_framework import serializers


class ZenModelSerializeCharField(serializers.CharField):
    """
    Zen[Model+Serializer]IntegerField

    Model object on write, Serialized data or Primary key on read

    Default filtered by "id", can be customized with param: filterBy
    """

    def __init__(
        self,
        model: Model,
        serializer=None,
        filter_by="id",
        required=False,  # Required is set to False as default
        **kwargs,
    ):
        self.model = model
        self.serializer = serializer
        self.filter_by = filter_by
        self.fields = kwargs.pop("fields", None)
        self.exclude_fields = kwargs.pop("exclude_fields", None)
        kwargs["error_messages"] = {
            "model_invalid": _(f"Can't find {model.__name__} of given id.")
        }
        kwargs["required"] = required
        super().__init__(**kwargs)

    def to_internal_value(self, data):
        data = super().to_internal_value(data)  # validate as string first
        if not self.model.objects.filter(
            **{f"{self.filter_by}__exact": data}
        ).exists():
            self.fail("model_invalid")
        return self.model.objects.filter(
            **{f"{self.filter_by}__exact": data}
        ).first()

    def to_representation(self, value):
        if not self.serializer:
            return value.pk
        kwargs = {}
        if self.fields:
            kwargs["fields"] = self.fields
        if self.exclude_fields:
            kwargs["exclude_fields"] = self.exclude_fields
        context = getattr(self.parent, "context", {})
        return self.serializer(value, context=context, **kwargs).data
