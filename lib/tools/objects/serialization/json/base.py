import json


class UniversalJsonSerializer(json.JSONEncoder):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.serializers = {}

    def register_serializer(self, type_, serializer):
        """Register a serializer for a given type."""
        self.serializers[type_] = serializer

    def default(self, *args, **kwargs):
        """Handles arbitrary types based on registered serializers."""
        # We assume the first argument is the object
        if args:
            obj = args[0]
            args = args[1:]
        # Try to get a custom serializer for this object's type
        serializer = self.serializers.get(type(obj))

        # If a serializer was found, use it
        if serializer is not None:
            return serializer(obj, *args, **kwargs)

        # Otherwise, fall back to the superclass default method
        return super().default(obj, *args, **kwargs)
