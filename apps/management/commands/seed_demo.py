from django.core.management.base import BaseCommand
from django.utils import timezone

from apps.models import Employee, LoyaltyCard, Wash


class Command(BaseCommand):
    help = "Demo uchun yuvuvchilar, sodiq mijoz va faol navbat yaratadi (takroran ishlatish mumkin)."

    def handle(self, *args, **options):
        staff = []
        for name, percent in (("Azizbek", 40), ("Javohir", 40), ("Sardor", 35)):
            employee, _ = Employee.objects.get_or_create(
                name=name,
                defaults={"commission_percent": percent, "active": True},
            )
            staff.append(employee)

        phone = "+998900000001"
        card, created = LoyaltyCard.objects.get_or_create(
            phone=phone,
            defaults={"customer_name": "Demo mijoz", "paid_washes": 4},
        )
        if created:
            self.stdout.write("Demo mijoz 4 ta pullik yuvish bilan tayyorlandi.")

        Wash.objects.get_or_create(
            plate="01 A 001 AA",
            defaults={
                "customer_name": "Demo mijoz",
                "phone": phone,
                "car_type": "sedan",
                "service": "simple",
                "price": 30000,
                "employee": staff[0],
                "box": 1,
                "status": "washing",
            },
        )
        Wash.objects.get_or_create(
            plate="01 B 002 BB",
            defaults={
                "customer_name": "Navbatdagi mijoz",
                "phone": "+998900000002",
                "car_type": "crossover",
                "service": "complex",
                "price": 60000,
                "employee": staff[1],
                "status": "waiting",
                "appointment_at": timezone.now(),
            },
        )
        self.stdout.write(self.style.SUCCESS(
            "Demo tayyor: ‘Demo mijoz’ (01 A 001 AA) yuvishini ‘Yakunlandi’ qiling; "
            "5-chi pullik yuvishdan so‘ng unga 1 ta bepul yuvish beriladi."
        ))
