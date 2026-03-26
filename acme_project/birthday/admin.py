from django.contrib import admin

from birthday.models import Birthday

admin.site.empty_value_display = 'Не задано'

# class IceCreamInline(admin.TabularInline):
#     model = IceCream
#     extra = 0

@admin.register(Birthday)
class BirthdayAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'first_name',
        'last_name',
        'birthday',
    )
    list_editable = (
        'first_name',
        'last_name',
        'birthday',
    )    
    search_fields = ('first_name',) 
    # list_filter = ('birthday',)
    list_display_links = ('id',)
    # filter_horizontal = ('toppings',)

