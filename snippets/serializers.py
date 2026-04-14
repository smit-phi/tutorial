from rest_framework import serializers
from snippets.models import Snippet

class SnippetSerializer(serializers.ModelSerializer):
    """
    It's important to remember that ModelSerializer classes don't do anything particularly 
    magical, they are simply a shortcut for creating serializer classes:
        An automatically determined set of fields.
        Simple default implementations for the create() and update() methods.
    """
    class Meta:
        model = Snippet
        fields = ["id", "title", "code", "linenos", "language"]
