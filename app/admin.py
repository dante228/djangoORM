from django.contrib import admin
from .models import Role, User, Task, Post, Comment

admin.site.register(Role)
admin.site.register(User)
admin.site.register(Task)
admin.site.register(Post)
admin.site.register(Comment)
