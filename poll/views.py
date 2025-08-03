from django.shortcuts import render, reverse, redirect, get_object_or_404
from django.http import Http404, HttpResponse,HttpResponseRedirect
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.views.generic import View 
from django.views.generic.edit import CreateView
from poll.models import Question_Model, Choice_Model, Answer_Model
from poll.forms import PollForm, ChoiceForm
from ems.decorators import  admin_only # , admin_hr_required
from django.contrib.auth.models import User
from django.contrib import messages

# http://127.0.0.1:8000/admin/auth/group/ --> In Django Administration
# create the groups "consumer" and "admin" --> both are called in decorators.py
class PollView(View):
    #decorators = [login_required , admin_only]
    #@method_decorator(decorators)
    def get(self, request , id=None):
        if id:
            question = get_object_or_404(Question_Model , id=id)
            poll_form = PollForm(instance = question)
            choices = question.choice_model_set.all()
            choice_forms = [ChoiceForm(prefix=str(choice.id) , instance=choice) for choice in choices ]
            template = 'polls/edit_poll.html'
        else:
            poll_form = PollForm(instance = Question_Model())
            choice_forms = [ChoiceForm(prefix=str(x), instance=Choice_Model()) for x in range(3)]
            template = 'polls/new_poll.html'
        context = {'poll_form' : poll_form , 'choice_forms' : choice_forms}
        return render(request , template , context)

    #@method_decorator(decorators)
    def post(self, request):
        context = {}
        poll_form = PollForm(request.POST , instance=Question_Model())
        choice_forms = [ChoiceForm(request.POST , prefix=str(x) , 
                        instance=Choice_Model()) for x in range(0,3)]

        if poll_form.is_valid() and all([cf.is_valid() for cf in choice_forms]):
            new_poll = poll_form.save(commit=False)
            new_poll.created_by = request.user 
            new_poll.save() 
            for cf in choice_forms:
                new_choice = cf.save(commit=False) 
                new_choice.question = new_poll
                new_choice.save()
            return HttpResponseRedirect('/polls/list')
        context = {'poll_form' : poll_form , 'choice_forms' : choice_forms}
        return render(request , 'polls/new_poll.html' , context)

    #@method_decorator(decorators)
    def put(self, request , id=None):
        context = {}
        question = get_object_or_404(Question_Model , id=id)
        poll_form = PollForm(request.POST , instance=question)
        choice_forms = [ChoiceForm(request.POST , prefix=str(choice.id),
                        instance=choice) for choice in question.choices]

        # question.choice_set.all() == question.choices

        if poll_form.is_valid() and all([cf.is_valid() for cf in choice_forms]):
            new_poll = poll_form.save(commit=False)
            new_poll.created_by = request.user 
            new_poll.save() 
            for cf in choice_forms:
                new_choice = cf.save(commit=False) 
                new_choice.question = new_poll
                new_choice.save()
            # return HttpResponseRedirect('/poll/list')
            return redirect ('polls_list_name')
        template = 'polls/edit_poll.html'
        context = {'poll_form' : poll_form , 'choice_forms' : choice_forms}
        return render(request , template , context)

    #@method_decorator(decorators)
    def delete(self, request, id=None):
        question = get_object_or_404(Question_Model)
        question.delete()
        return redirect('polls_list_name')


@login_required(login_url="/login/")
def index(request):
    context = {}
    questions = Question_Model.objects.all()
    context['title'] = 'polls'
    context['questions'] = questions
    return render(request, 'polls/index.html', context)

@login_required(login_url="/login/")
def details_function(request , id=None):
    context = {}    ## <a href = "/polls/{{question.id}}/details/">
    try:            ##  <a href = "{% url 'poll_details_name' question.id  %}"> {{question.title}} </a> ## index.html
        question = Question_Model.objects.get(id=id)
    except:
        raise Http404
    context['question'] = question
    return render(request, 'polls/details.html', context)

@login_required(login_url="/login/")
def vote_poll_function(request, id=None): ## questions = Question_Model.objects.all()  ## views.py
    if request.method == "GET":           ## {% for question in questions %}           ## index.html
        try:                              ## <a href = "{% url 'vote_poll_name' question.id  %}">  ## index.html
            question = Question_Model.objects.get(id=id)
        except:
            raise Http404
        context = {}
        context['question'] = question

        return render(request, 'polls/vote_poll.html', context)

    if request.method == "POST": ## <form method="POST" action="/polls/{{question.id}}/">  ## index.html
        user_id = 1             ## <form method="POST" action="{% url 'vote_poll_name' question.id %}">  ## index.html
        choice_id = request.POST.get('choice')
        choice_voted = Choice_Model.objects.get(id = choice_id)
        ## Answer_Model.objects.get(choice__id = choice_id)
        ## Answer_Model.objects.get(choice__text = choice_id)
        ## Answer_Model.objects.get(choice__question = choice_id)
        save_answer = Answer_Model()
        save_answer.choice = choice_voted
        save_answer.answered_by = request.user
        try:
            save_answer.save()
        # ret = Answer_Model.objects.create(answered_by_id=request.user.id, choice_id=choice_id)
        #if ret:
            messages.info(request, 'Vote successfully computed')
            return HttpResponseRedirect(reverse('vote_poll_name', args=[id]))
            #return HttpResponse("Your vote is done successfully")
        #else:
        except:
            return HttpResponse("Your vote is not done successfully")

@login_required(login_url="/login/")
def polls_add_function(request):
    return render(request, 'polls_model/polls_add.html')

@login_required(login_url="/login/")
def polls_add_submit_function(request):
    if request.method == "POST":
        question_title = request.POST.get('question')
        save_question = Question_Model()
        save_question.title = question_title
        save_question.status = 'active'
        save_question.created_by =  request.user  # created_by = models.ForeignKey(User, ...)
        save_question.save()

        choices = request.POST.getlist('choices')
        for choice in choices:
            save_choice = Choice_Model()          # class Choice_Model(models.Model):
            save_choice.question = save_question  # question = models.ForeignKey(Question_Model, on_delete=models.CASCADE)
            save_choice.text = choice             # text = models.TextField(null=True, blank=True)
            save_choice.save()

        return HttpResponseRedirect(reverse('polls_add_name'))
        # redirect to the function --> def polls_add_function(request):
    else:
        return render(request, 'polls_model/polls_add.html')

@login_required(login_url="/login/")
def polls_edit_function(request):
    context = {}
    questions = Question_Model.objects.all()
    context['title'] = 'polls'
    context['questions'] = questions
    return render(request, 'polls_model/polls_edit.html', context)

@login_required(login_url="/login/")
def polls_delete_function(request):
    context = {}
    questions = Question_Model.objects.all()
    context['title'] = 'polls'
    context['questions'] = questions
    return render(request, 'polls_model/polls_delete.html', context)