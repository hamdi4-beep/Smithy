from datetime import datetime

from lib.tools.objects.serialization.json.base import UniversalJsonSerializer
from lib.tools.objects.serialization.json.serializers.datetime import isoformat

# Instantiate the custom JSON encoder
serializer = UniversalJsonSerializer()

# Register datetime serializer
serializer.register_serializer(datetime, isoformat)

# "Export" a variable to be used by other packages
ultra_json_serializer = serializer
