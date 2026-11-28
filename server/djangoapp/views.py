import json

from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET, require_POST

from .models import CarMake, CarModel, Dealer, DealerReview


def _dealer_dict(d):
    return {
        "id": d.id,
        "full_name": d.full_name,
        "address": d.address,
        "city": d.city,
        "state": d.state,
        "zip": d.zip,
        "lat": d.lat,
        "long": d.long,
    }


def _review_dict(r):
    return {
        "id": r.id,
        "dealership": r.dealer_id,
        "name": r.name,
        "review": r.review,
        "purchase": r.purchase,
        "sentiment": r.sentiment,
    }


def _parse(request):
    try:
        return json.loads(request.body or b"{}")
    except json.JSONDecodeError:
        return None


@csrf_exempt
@require_POST
def login_user(request):
    data = _parse(request)
    if data is None:
        return JsonResponse({"error": "invalid json"}, status=400)
    user = authenticate(username=data.get("userName", ""), password=data.get("password", ""))
    if user is None:
        return JsonResponse({"userName": data.get("userName", ""), "status": "Authentication failed"}, status=401)
    login(request, user)
    return JsonResponse({"userName": user.username, "status": "Authenticated"})


@csrf_exempt
def logout_user(request):
    username = request.user.username if request.user.is_authenticated else ""
    logout(request)
    return JsonResponse({"userName": username, "status": "Logged out"})


@csrf_exempt
@require_POST
def register_user(request):
    data = _parse(request)
    if data is None:
        return JsonResponse({"error": "invalid json"}, status=400)
    username = data.get("userName", "")
    if not username or not data.get("password"):
        return JsonResponse({"error": "userName and password are required"}, status=400)
    if User.objects.filter(username=username).exists():
        return JsonResponse({"userName": username, "error": "Already Registered"}, status=409)
    user = User.objects.create_user(
        username=username,
        password=data["password"],
        first_name=data.get("firstName", ""),
        last_name=data.get("lastName", ""),
        email=data.get("email", ""),
    )
    login(request, user)
    return JsonResponse({"userName": user.username, "status": "Authenticated"})


@require_GET
def home(request):
    dealers = Dealer.objects.all().order_by("id")
    states = sorted(set(Dealer.objects.values_list("state", flat=True)))
    return render(request, "index.html", {"dealers": dealers, "states": states})


@require_GET
def get_dealers(request):
    dealers = [_dealer_dict(d) for d in Dealer.objects.all().order_by("id")]
    return JsonResponse({"dealers": dealers})


@require_GET
def get_dealers_by_state(request, state):
    dealers = [_dealer_dict(d) for d in Dealer.objects.filter(state__iexact=state).order_by("id")]
    return JsonResponse({"state": state, "dealers": dealers})


@require_GET
def get_dealer_by_id(request, dealer_id):
    try:
        d = Dealer.objects.get(id=dealer_id)
    except Dealer.DoesNotExist:
        return JsonResponse({"error": "dealer not found"}, status=404)
    return JsonResponse({"dealer": _dealer_dict(d)})


@require_GET
def get_dealer_reviews(request, dealer_id):
    reviews = [_review_dict(r) for r in DealerReview.objects.filter(dealer_id=dealer_id).order_by("id")]
    return JsonResponse({"dealer_id": dealer_id, "reviews": reviews})


@csrf_exempt
@require_POST
def add_review(request):
    if not request.user.is_authenticated:
        return JsonResponse({"error": "login required"}, status=401)
    data = _parse(request)
    if data is None:
        return JsonResponse({"error": "invalid json"}, status=400)
    review = DealerReview.objects.create(
        dealer_id=data["dealership"],
        name=data.get("name", request.user.username),
        review=data["review"],
        purchase=bool(data.get("purchase", False)),
        sentiment=analyze_sentiment(data["review"]),
    )
    return JsonResponse(_review_dict(review), status=201)


@require_GET
def get_car_makes(request):
    makes = []
    for make in CarMake.objects.all().order_by("id"):
        makes.append({
            "id": make.id,
            "name": make.name,
            "models": [{"name": m.name, "type": m.type, "year": m.year} for m in make.models.all()],
        })
    return JsonResponse({"CarMakes": makes})


POSITIVE_WORDS = {"fantastic", "great", "excellent", "good", "amazing", "wonderful", "love", "best", "happy", "helpful"}
NEGATIVE_WORDS = {"bad", "terrible", "awful", "poor", "worst", "hate", "rude", "slow", "broken", "disappointed"}


def analyze_sentiment(text):
    """Simple keyword-based sentiment. Not an ML model; replaces an external NLU API."""
    words = {w.strip(".,!?").lower() for w in text.split()}
    pos = len(words & POSITIVE_WORDS)
    neg = len(words & NEGATIVE_WORDS)
    if pos > neg:
        return "positive"
    if neg > pos:
        return "negative"
    return "neutral"


@require_GET
def analyze_review(request, text):
    return JsonResponse({"sentiment": analyze_sentiment(text), "text": text})
