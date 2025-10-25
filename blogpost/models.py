from django.db import models

class Author(models.Model):
    bio = models.TextField(blank=True, null=True)
    def __str__(self):
        return f'Author {self.id}'

class BlogPost(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    published_date = models.DateTimeField(blank=True, null=True)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)

    def __str__(self):
        return self.title
