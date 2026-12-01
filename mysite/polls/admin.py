from django.contrib import admin

from .models import Choice, Question, Vote


class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 0
    list_display = ["choice_text", "question", "votes", "voters_list"]
    readonly_fields = ["voters_list"]

    @admin.display(description="Voters")
    def voters_list(self, obj):
        voter_usernames = Vote.objects.filter(choice=obj).values_list("voter__username", flat=True).distinct()
        return ", ".join(voter_usernames) if voter_usernames else ""


class QuestionAdmin(admin.ModelAdmin):
    fieldsets = [
        (None, {"fields": ["question_text", "tag"]}),
        ("Date information", {"fields": ["pub_date"], "classes": ["collapse"]}),
    ]
    inlines = [ChoiceInline]
    list_display = ["question_text", "tag", "pub_date", "was_published_recently"]
    list_filter = ["pub_date", "tag"]
    search_fields = ["question_text", "tag"]


admin.site.register(Question, QuestionAdmin)
admin.site.register(Vote)
admin.site.register(Choice)
