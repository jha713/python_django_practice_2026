from django.contrib import admin
from django.urls import path , include
# from .views import post_list
from .views import CreatePostView, PostListView , create_post , post_list_fun
urlpatterns = [
    path('', PostListView.as_view(), name='post_list'),
    path('create_form/', create_post, name='create_post'),
    path('post_list/', post_list_fun, name='post_list_fun'),
    path('create/', CreatePostView.as_view(), name='create_post'),     
]