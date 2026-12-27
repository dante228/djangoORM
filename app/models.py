from django.db import models
from django.contrib.auth.models import Group


class Role(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name


class User(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField(max_length=200, unique=True)
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
    groups = models.ManyToManyField(
    Group,
    blank=True,
    related_name='custom_users'
)
    def __str__(self):
        return f"{self.name}-{self.role.name}"



class Task(models.Model):
    status_choices = [
        ('in_progress', 'В процесі'),
        ('done', 'Виконано'),
        ('paused', 'Відкладено')
    ]

    title = models.CharField(max_length=100)
    description = models.TextField()
    status = models.CharField(
        max_length=100,
        choices=status_choices,
        default='in_progress'
    )
    assigned_to = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.title




class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Comment(models.Model):
    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name='comments'
    )
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comment by {self.author.name} on {self.post.title}"
