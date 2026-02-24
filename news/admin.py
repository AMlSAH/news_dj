from django.contrib import admin
from django.forms import BaseInlineFormSet
from django.core.exceptions import ValidationError
from .models import Tag, Article, Scope

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


class ScopeInlineFormset(BaseInlineFormSet):
    def clean(self):
        
        super().clean()
        main_count = 0
        for form in self.forms:
            
            if self.can_delete and self._should_delete_form(form):
                continue
            
            if form.is_valid() and form.cleaned_data and not form.cleaned_data.get('DELETE', False):
                if form.cleaned_data.get('is_main'):
                    main_count += 1

        if main_count == 0:
            raise ValidationError('Укажите основной раздел (отметьте один из разделов как основной).')
        if main_count > 1:
            raise ValidationError('Основным может быть только один раздел.')

class ScopeInline(admin.TabularInline):
    model = Scope
    formset = ScopeInlineFormset
    extra = 1
    verbose_name = 'Тематический раздел'
    verbose_name_plural = 'Тематические разделы'

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'published_at')
    list_filter = ('published_at',)
    search_fields = ('title', 'text')
    inlines = [ScopeInline]
