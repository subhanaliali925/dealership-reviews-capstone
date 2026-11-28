from django.urls import path

from . import views

app_name = "djangoapp"

urlpatterns = [
    path("login", views.login_user, name="login"),
    path("logout", views.logout_user, name="logout"),
    path("register", views.register_user, name="register"),
    path("get_dealers", views.get_dealers, name="get_dealers"),
    path("get_dealers/<str:state>", views.get_dealers_by_state, name="get_dealers_by_state"),
    path("dealer/<int:dealer_id>", views.get_dealer_by_id, name="get_dealer_by_id"),
    path("dealer_reviews/<int:dealer_id>", views.get_dealer_reviews, name="get_dealer_reviews"),
    path("add_review", views.add_review, name="add_review"),
    path("dealer_page/<int:dealer_id>", views.dealer_page, name="dealer_page"),
    path("review_dealer", views.review_dealer, name="review_dealer"),
    path("get_cars", views.get_car_makes, name="get_cars"),
    path("analyze/<str:text>", views.analyze_review, name="analyze_review"),
]
