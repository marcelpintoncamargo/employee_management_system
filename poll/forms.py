from django import forms
from poll.models import Question_Model, Choice_Model

class PollForm(forms.ModelForm):
    title = forms.CharField(max_length = 255 , label = "Question")

    class Meta:
        model = Question_Model
        fields = ['title','status']


class ChoiceForm(forms.ModelForm):
    text = forms.CharField(max_length=  255 , label = "Choice")

    class Meta:
        model = Choice_Model
        exclude = ('question',)