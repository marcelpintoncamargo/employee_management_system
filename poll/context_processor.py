from poll.models import Question_Model

def polls_count(request):
    count = Question_Model.objects.count()
    print ("Polls count - ", count)
    return {"polls_count" : count}