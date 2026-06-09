from django.contrib import admin
from .models import Diretor, Atores, Filme

# Register your models here.


admin.site.register(Diretor)
admin.site.register(Atores)
admin.site.register(Filme)