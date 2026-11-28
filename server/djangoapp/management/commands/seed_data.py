from django.core.management.base import BaseCommand

from djangoapp.models import CarMake, CarModel, Dealer, DealerReview


class Command(BaseCommand):
    help = "Load sample dealers, reviews and car makes for local testing."

    def handle(self, *args, **options):
        if Dealer.objects.exists():
            self.stdout.write("Sample data already present.")
            return

        d1 = Dealer.objects.create(full_name="Alpha Motors", address="12 Elm St", city="Wichita", state="Kansas", zip="67201")
        d2 = Dealer.objects.create(full_name="Beta Auto Sales", address="88 Oak Ave", city="Topeka", state="Kansas", zip="66601")
        d3 = Dealer.objects.create(full_name="Gamma Cars", address="5 Pine Rd", city="Austin", state="Texas", zip="73301")

        DealerReview.objects.create(dealer=d1, name="Ali", review="Fantastic services and friendly staff", purchase=True, sentiment="positive")
        DealerReview.objects.create(dealer=d1, name="Sara", review="Slow service, disappointed", purchase=False, sentiment="negative")
        DealerReview.objects.create(dealer=d3, name="Omar", review="Great prices", purchase=True, sentiment="positive")

        toyota = CarMake.objects.create(name="Toyota", description="Japanese automaker")
        CarModel.objects.create(car_make=toyota, name="Corolla", type="SEDAN", year=2023)
        CarModel.objects.create(car_make=toyota, name="RAV4", type="SUV", year=2023)
        ford = CarMake.objects.create(name="Ford", description="American automaker")
        CarModel.objects.create(car_make=ford, name="F-150", type="TRUCK", year=2023)

        self.stdout.write(self.style.SUCCESS("Sample data loaded."))
