from rest_framework import serializers
from snippets.models import Snippet
from django.contrib.auth.models import User



class SnippetSerializer(serializers.HyperlinkedModelSerializer):
    owner = serializers.ReadOnlyField(source="owner.username")
    highlight = serializers.HyperlinkedIdentityField(
        view_name="snippet-highlight", format="html"
    )

    class Meta:
        model = Snippet
        fields = [
            "url",
            "id",
            "highlight",
            "owner",
            "title",
            "code",
            "linenos",
            "language",
            "style",
        ]



# class SnippetSerializer(serializers.ModelSerializer):
#     """
#     It's important to remember that ModelSerializer classes don't do anything particularly 
#     magical, they are simply a shortcut for creating serializer classes:
#         An automatically determined set of fields.
#         Simple default implementations for the create() and update() methods.
#     """

#     """
#     This field 'owner' is doing something quite interesting. The source argument controls which 
#     attribute is used to populate a field, and can point at any attribute on the serialized 
#     instance. It can also take the dotted notation shown above, in which case it will traverse 
#     the given attributes, in a similar way as it is used with Django's template language.

#     The field we've added is the untyped ReadOnlyField class, in contrast to the other typed fields, 
#     such as CharField, BooleanField etc... The untyped ReadOnlyField is always read-only, and will 
#     be used for serialized representations, but will not be used for updating model instances when 
#     they are deserialized. We could have also used CharField(read_only=True) here.
#     """
#     owner = serializers.ReadOnlyField(source="owner.username")

#     class Meta:
#         model = Snippet
#         fields = ["id", "title", "code", "linenos", "language", "owner"]


"""
Because 'snippets' is a reverse relationship on the User model, it will not be included by default
when using the ModelSerializer class, so we needed to add an explicit field for it.
"""

class UserSerializer(serializers.ModelSerializer):
    snippets = serializers.PrimaryKeyRelatedField(
        many=True, queryset=Snippet.objects.all()
    )

    class Meta:
        model = User
        fields = ["id", "username", "snippets"]
