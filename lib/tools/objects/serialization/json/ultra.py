from datetime import datetime

from lib.tools.objects.serialization.json.base import UniversalJsonSerializer
from lib.tools.objects.serialization.json.serializers.datetime import isoformat


# "Export" a variable to be used by other packages
class UltraJsonSerializer:
    def __init__(self, **kwargs):
        self.serializer = UniversalJsonSerializer(**kwargs)
        self.serializer.register_serializer(datetime, isoformat)

    def encode(self, obj):
        return self.serializer.encode(obj)

    def iterencode(self, obj):
        return self.serializer.iterencode(obj)
