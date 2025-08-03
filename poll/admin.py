from django.contrib import admin
from poll.models import Question_Model, Choice_Model, Answer_Model

class QuestionAdmin(admin.ModelAdmin):
    list_display = ['rename_title', 'rename_created_by']

    def rename_title(self, obj):
        return obj.title
    rename_title.short_description = 'list all questions'

    def rename_created_by(self, obj):       ## return obj.created_by.profile.designation
        return obj.created_by.username      ## return obj.created_by.profile.designation
    rename_created_by.short_description = 'Created by'


class ChoiceAdmin(admin.ModelAdmin):        ## http://127.0.0.1:8000/admin/poll/choice_model/
    readonly_fields = ['rename_text', 'rename_votes_admin']
    list_display = ['rename_question', 'rename_text', 'rename_votes_admin']

    def rename_question(self, obj):
        return obj.question
    rename_question.short_description = 'List all questions'

    def rename_text(self, obj):
        return obj.text
    rename_text.short_description = 'List all choices'

    def rename_votes_admin(self, obj):
        return obj.votes_admin
    rename_votes_admin.short_description = 'Total votes for this choice'

    class Meta:
        model = Choice_Model

class AnswerAdmin(admin.ModelAdmin):               ## http://127.0.0.1:8000/admin/poll/answer_model/
    list_display = ['rename_answered_by' , 'rename_created_by','rename_answer_question' , 'rename_answer_choice']
    ordering = ["choice__question"]
    #list_display_links = ["user"]
    #list_editable = ['user']

    # The value of 'list_display[1]' refers to 'choice__question__created_by__username', which is not a callable,
    # an attribute of 'AnswerAdmin' , or an attribute or method on 'poll.Answer_Model'.

    # list_filter = ['choice']

    # search_fields = ['foreign_key__related_fieldname']
    search_fields = ['user__username', 'choice__question__created_by__username']

    def rename_answered_by(self, obj):
        return obj.answered_by.username       # return obj.user.profile.designation
    rename_answered_by.short_description = 'Answered by'

    def rename_answer_question(self, obj):
        return obj.choice.question         ## return obj.answer_question
    rename_answer_question.short_description = 'Question'

    def rename_answer_choice(self, obj):
        return obj.choice.text  ## return obj.answer_question
    rename_answer_choice.short_description = 'Choice'

    def rename_created_by(self, obj):
        return obj.choice.question.created_by.username
    rename_created_by.short_description = 'Created by'

    class Meta:
        model = Answer_Model

admin.site.register(Question_Model, QuestionAdmin)
admin.site.register(Choice_Model,ChoiceAdmin)
admin.site.register(Answer_Model,AnswerAdmin)