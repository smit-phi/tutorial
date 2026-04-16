from django.urls import path, include
from rest_framework.routers import DefaultRouter

from snippets import views

router = DefaultRouter()
router.register(r"snippets", views.SnippetViewSet, basename="snippet")
router.register(r"users", views.UserViewSet, basename="user")


"""
The DefaultRouter class we're using also automatically creates the API root view 
for us, so we can now delete the api_root function from our views module.
"""
# The API URLs are now determined automatically by the router.
urlpatterns = [
    path("", include(router.urls)),
]



































# from rest_framework.urlpatterns import format_suffix_patterns
# from snippets.views import api_root, SnippetViewSet, UserViewSet
# from rest_framework import renderers

# snippet_list = SnippetViewSet.as_view({"get": "list", "post": "create"})
# snippet_detail = SnippetViewSet.as_view({"get": "retrieve", "put": "update", "patch": "partial_update", "delete": "destroy"})
# snippet_highlght = SnippetViewSet.as_view({"get": "highlight"}, renderer_classes=[renderers.StaticHTMLRenderer])

# user_list = UserViewSet.as_view({"get": "list"})
# user_detail = UserViewSet.as_view({"get": "retrieve"})

# urlpatterns = [
#     path("", api_root),
#     path("snippets/", snippet_list, name="snippet-list"),
#     path("snippets/<int:pk>/", snippet_detail, name="snippet-detail"),
#     path("snippets/<int:pk>/highlight/", snippet_highlght, name="snippet-highlight"),
#     path("users/", user_list, name="user-list"),
#     path("users/<int:id>/", user_detail, name="user-detail"),
# ]

# urlpatterns = format_suffix_patterns(urlpatterns)