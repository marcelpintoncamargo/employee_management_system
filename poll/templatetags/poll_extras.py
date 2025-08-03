from django import template 
from poll.models import Question_Model

register = template.Library() 

def upper(value):
    """Converts a string into all upercase """
    return value.upper()

# def upper(value , n):
#     """Converts a string into all upercase """
#     return value.upper()[0:n]

register.filter('upper',upper)

@register.simple_tag()
def recent_polls(n=5):
    """ Return recent n polls"""
    questions = Question_Model.objects.all().order_by('-updated_at')
    return questions[0:n]
