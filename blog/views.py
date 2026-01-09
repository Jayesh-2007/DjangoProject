from django.shortcuts import  get_object_or_404, render
from blog.models import Post

def postDetail(request, pk):
    post = get_object_or_404(Post,pk = pk)
    context = {"post": post}
    return render(request, 'postDetail.html', context)