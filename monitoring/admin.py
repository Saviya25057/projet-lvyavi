from django.contrib import admin

# Register your models here.


from django.contrib import admin
from .models import ErrorLog


@admin.register(ErrorLog)
class ErrorLogAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'level',
        'source',
        'timestamp',
        'status',
    )

    list_filter = ('level', 'status', 'timestamp')

    search_fields = ('title', 'message', 'source')

    ordering = ('-timestamp',)
