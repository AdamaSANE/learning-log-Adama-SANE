from django.contrib import admin

from learning_logs.models import Entry, Topic


class EntryInline(admin.TabularInline):
	model = Entry
	extra = 1
	fields = ("text",)


@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
	list_display = ("text", "date_added")
	search_fields = ("text",)
	ordering = ("-date_added",)
	inlines = [EntryInline]


@admin.register(Entry)
class EntryAdmin(admin.ModelAdmin):
	list_display = ("topic", "short_text", "date_added")
	list_filter = ("topic", "date_added")
	search_fields = ("text", "topic__text")
	ordering = ("-date_added",)

	def short_text(self, obj):
		return (obj.text[:60] + "...") if len(obj.text) > 60 else obj.text

	short_text.short_description = "Entry"