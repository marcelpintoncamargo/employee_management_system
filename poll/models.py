from django.db import models
from django.contrib.auth.models import User
from datetime import datetime

class Question_Model(models.Model):
    id = models.AutoField(primary_key=True)
    title = models.TextField(null=True, blank=True)
    status = models.CharField(default='inactive', max_length=10)
    created_by = models.ForeignKey(User, null=True, blank=True, on_delete=models.CASCADE)

    start_date = models.DateTimeField(default=datetime.now, blank=True)
    end_date = models.DateTimeField(null=True, blank=True)
    create_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
    ## This info will be passed to admin site and also for next class ForeignKey

    @property
    def choices(self):
        return self.choice_model_set.all()   # reverse related object lookup.
                                             # The _set object is made available when related_name is not specified.
        #return self.choice_model_set.select_related('question') # .only('text')
        #return self.choice_model_set.order_by('text', 'create_at')
        #return self.choice_model_set.filter()
        # It will return all the choices of this specific question !

    ## queryset operations: filter, all, order_by, exclude, annotate


class Choice_Model(models.Model):
    id = models.AutoField(primary_key=True)
    question = models.ForeignKey(Question_Model, on_delete=models.CASCADE)
    text = models.TextField(null=True, blank=True)

    create_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return "{0} {1} {2}".format(self.question, '', self.text)
    ## This info will be passed to admin site and also for next class ForeignKey

    @property
    def votes(self):
        return self.answer_model_set.count()
    # It will return number of answers for this choice !

    @property
    def votes_admin(self):
        return "Total votes for this choice: {0}".format(self.answer_model_set.count())


class Answer_Model(models.Model):
    id = models.AutoField(primary_key=True)
    answered_by = models.ForeignKey(User, on_delete=models.CASCADE)
    choice = models.ForeignKey(Choice_Model, on_delete=models.CASCADE)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        # return self.user.first_name + '-' + self.choice.text
        return '{}'.format(self.choice.question)  # Error return a non-string
    ## This info will be passed to admin site and also for next class ForeignKey

    @property
    def answer_question(self):
        return self.choice.question

# That's the Django metaclass magic in action! Since you have a foreign key from Choice model to the Question model,
# you will automatically get the inverse relation on instances of the question model back to the set of possible choices.
# question.choice_set.all is the queryset of choices which point to your question instance as the foreign key.

# The default name for this inverse relationship is choice_set (because the related model is named Choice).
# But you can override this default name by specifying the related_name kwarg on the foreign key:

#class Choice(models.Model):
#    ...
#    question = models.ForeignKey(Question, related_name='choices')