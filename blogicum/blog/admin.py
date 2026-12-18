from django.contrib import admin

from .models import Category, Comment, Location, Post


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'slug',
        'is_published',
        'created_at',
    )
    list_editable = ('is_published',)
    search_fields = ('title', 'slug')
    list_filter = ('is_published',)


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'is_published',
        'created_at',
    )
    list_editable = ('is_published',)
    search_fields = ('name',)
    list_filter = ('is_published',)


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'author',
        'category',
        'pub_date',
        'is_published',
        'is_hidden_by_admin',
    )
    list_editable = ('is_published',)
    list_filter = ('is_published', 'is_hidden_by_admin', 'category', 'location')
    search_fields = ('title', 'text')
    list_per_page = 10
    actions = ('unpublish_posts',)

    @admin.action(description='Снять выбранные публикации с публикации')
    def unpublish_posts(self, request, queryset):
        updated = queryset.update(
            is_published=False,
            is_hidden_by_admin=True,
        )
        self.message_user(
            request,
            f'Снято с публикации постов: {updated}.',
        )

    def save_model(self, request, obj, form, change):
        if not obj.is_published and (
            not change or 'is_published' in form.changed_data
        ):
            obj.is_hidden_by_admin = True
        elif obj.is_published:
            obj.is_hidden_by_admin = False
        super().save_model(request, obj, form, change)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('text', 'post', 'author', 'created_at')
    search_fields = ('text', 'author__username', 'post__title')
    list_filter = ('author', 'post', 'created_at')
    list_per_page = 10