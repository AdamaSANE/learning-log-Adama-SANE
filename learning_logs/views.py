from django.shortcuts import render
from .models import Topic


# Create your views here.
def index(request):
    """The home page for learning logs."""
    return render(request, 'learning_logs/index.html')

def topics(request):
    """Displays a list of all available topics."""
    # Récupère tous les sujets, triés par date d'ajout
    topics = Topic.objects.order_by('date_added')
    # Crée le contexte avec les données à transmettre au template
    context = {'topics': topics}
    # Passe le contexte au template
    return render(request, 'learning_logs/topics.html', context)
