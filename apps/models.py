from django.db import models


class Employee(models.Model):
    name = models.CharField("Ism", max_length=100)
    commission_percent = models.DecimalField("Foiz", max_digits=5, decimal_places=2, default=40)
    active = models.BooleanField("Faol", default=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Yuvuvchi"
        verbose_name_plural = "Yuvuvchilar"

    def __str__(self):
        return self.name


class Wash(models.Model):
    SERVICE_CHOICES = [("simple", "Oddiy"), ("complex", "Kompleks"), ("interior", "Faqat salon")]
    CAR_CHOICES = [("sedan", "Yengil mashina"), ("crossover", "Krossover"), ("van", "Damas / Labo")]
    STATUS_CHOICES = [("waiting", "Navbatda"), ("washing", "Yuvilmoqda"), ("done", "Yakunlandi"), ("cancelled", "Bekor qilindi")]
    customer_name = models.CharField("Mijoz", max_length=100)
    phone = models.CharField("Telefon", max_length=30, blank=True)
    plate = models.CharField("Davlat raqami", max_length=20, blank=True)
    car_type = models.CharField("Mashina turi", max_length=20, choices=CAR_CHOICES)
    service = models.CharField("Xizmat", max_length=20, choices=SERVICE_CHOICES)
    price = models.PositiveIntegerField("Narx (so'm)")
    employee = models.ForeignKey(Employee, verbose_name="Yuvuvchi", on_delete=models.PROTECT, related_name="washes")
    box = models.PositiveSmallIntegerField("Boks", choices=[(1, "1-boks"), (2, "2-boks"), (3, "3-boks")], null=True, blank=True)
    status = models.CharField("Holat", max_length=20, choices=STATUS_CHOICES, default="waiting")
    is_free = models.BooleanField("Bepul yuvish", default=False)
    appointment_at = models.DateTimeField("Yozilish vaqti", null=True, blank=True)
    created_at = models.DateTimeField("Yaratildi", auto_now_add=True)
    finished_at = models.DateTimeField("Yakunlandi", null=True, blank=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Yuvish"
        verbose_name_plural = "Yuvishlar"

    def __str__(self):
        return f"{self.customer_name} — {self.get_service_display()}"


class LoyaltyCard(models.Model):
    phone = models.CharField("Telefon", max_length=30, unique=True)
    customer_name = models.CharField("Mijoz", max_length=100, blank=True)
    paid_washes = models.PositiveSmallIntegerField("Bepul yuvishgacha hisob", default=0)
    free_washes = models.PositiveSmallIntegerField("Berilgan bepul yuvishlar", default=0)

    class Meta:
        verbose_name = "Doimiy mijoz"
        verbose_name_plural = "Doimiy mijozlar"

    def __str__(self):
        return f"{self.customer_name or self.phone} ({self.paid_washes}/5)"
