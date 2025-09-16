from django.shortcuts import get_object_or_404, redirect
from .models import Favorite
from django.contrib.auth.decorators import login_required

@login_required
def add_favorite(request, dest_id):
    destination = get_object_or_404(Destination, id=dest_id)
    Favorite.objects.get_or_create(user=request.user, destination=destination)
    return redirect('/')
def about(request):
    return render(request, 'about.html')
from django.shortcuts import render

# Create your views here.
from .models import Destination

def index(request):
    dests = Destination.objects.all()
    city = request.GET.get('city')
    departure = request.GET.get('departure')
    arrival = request.GET.get('arrival')
    budget = request.GET.get('budget')
    people = request.GET.get('people')
    category = request.GET.get('category')
    query = request.GET.get('q')

    if city:
        dests = dests.filter(Name__icontains=city)
    if query:
        dests = dests.filter(Name__icontains=query)
    if budget:
        try:
            budget_val = int(budget)
            dests = dests.filter(price__lte=budget_val)
        except ValueError:
            pass
    if category:
        dests = dests.filter(Desc__icontains=category)
    if people:
        # Example: filter by people if you have such a field
        pass
    if arrival:
        dests = dests.filter(Name__icontains=arrival)
    if departure:
        dests = dests.filter(Name__icontains=departure)

    # Currency converter logic
    converted_amount = None
    amount = request.GET.get('amount')
    from_currency = request.GET.get('from_currency')
    to_currency = request.GET.get('to_currency')
    currency_rates = {'USD': 1, 'BDT': 110, 'EUR': 0.92}  # Example rates
    if amount and from_currency and to_currency:
        try:
            amt = float(amount)
            usd_amt = amt / currency_rates.get(from_currency, 1)
            converted_amount = usd_amt * currency_rates.get(to_currency, 1)
        except Exception:
            converted_amount = None

    favorites = []
    if request.user.is_authenticated:
        favorites = Favorite.objects.filter(user=request.user).select_related('destination')
    return render(request, 'index.html', {
        'dests': dests,
        'converted_amount': converted_amount,
        'favorites': favorites
    })


from .forms import ItineraryForm
from .models import Itinerary
from django.contrib import messages

def add_itinerary(request):
    if request.method == 'POST':
        form = ItineraryForm(request.POST)
        if form.is_valid():
            itinerary = form.save(commit=False)
            itinerary.user = str(request.user)  # Replace with request.user for real user
            itinerary.save()
            messages.success(request, 'Itinerary added successfully!')
            return render(request, 'add_itinerary.html', {'form': ItineraryForm()})
    else:
        form = ItineraryForm()
    return render(request, 'add_itinerary.html', {'form': form})