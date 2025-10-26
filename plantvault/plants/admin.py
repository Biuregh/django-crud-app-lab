from django.contrib import admin
from .models import Plant, Watering, Tag

class WateringInline(admin.TabularInline):
    model = Watering
    extra = 0

@admin.register(Plant)
class PlantAdmin(admin.ModelAdmin):
    list_display = ('name', 'owner', 'species')
    list_filter = ('owner', 'tags')
    search_fields = ('name', 'species', 'description')
    inlines = [WateringInline]

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    search_fields = ('name',)

@admin.register(Watering)
class WateringAdmin(admin.ModelAdmin):
    list_display = ('plant', 'date')
    list_filter = ('date',)
