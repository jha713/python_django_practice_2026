from django.shortcuts import redirect, render
from blogapp.serializers import PostSerializer
from .models import Post
from rest_framework import generics
from .forms import PostForm


def post_list_fun(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'blogapp/post_list.html', {'posts': posts}) 

def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('post_list')
    else:
        form = PostForm()
    return render(request, 'blogapp/create_post.html', {'form': form}) 

class PostListView(generics.ListAPIView):
    queryset = Post.objects.all().order_by('-created_at')
    serializer_class = PostSerializer

class CreatePostView(generics.CreateAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
