from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Employee",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=100, verbose_name="Ism")),
                ("commission_percent", models.DecimalField(decimal_places=2, default=40, max_digits=5, verbose_name="Foiz")),
                ("active", models.BooleanField(default=True, verbose_name="Faol")),
            ],
            options={"verbose_name": "Yuvuvchi", "verbose_name_plural": "Yuvuvchilar", "ordering": ["name"]},
        ),
        migrations.CreateModel(
            name="LoyaltyCard",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("phone", models.CharField(max_length=30, unique=True, verbose_name="Telefon")),
                ("customer_name", models.CharField(blank=True, max_length=100, verbose_name="Mijoz")),
                ("paid_washes", models.PositiveSmallIntegerField(default=0, verbose_name="Bepul yuvishgacha hisob")),
                ("free_washes", models.PositiveSmallIntegerField(default=0, verbose_name="Berilgan bepul yuvishlar")),
            ],
            options={"verbose_name": "Doimiy mijoz", "verbose_name_plural": "Doimiy mijozlar"},
        ),
        migrations.CreateModel(
            name="Wash",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("customer_name", models.CharField(max_length=100, verbose_name="Mijoz")),
                ("phone", models.CharField(blank=True, max_length=30, verbose_name="Telefon")),
                ("plate", models.CharField(blank=True, max_length=20, verbose_name="Davlat raqami")),
                ("car_type", models.CharField(choices=[("sedan", "Yengil mashina"), ("crossover", "Krossover"), ("van", "Damas / Labo")], max_length=20, verbose_name="Mashina turi")),
                ("service", models.CharField(choices=[("simple", "Oddiy"), ("complex", "Kompleks"), ("interior", "Faqat salon")], max_length=20, verbose_name="Xizmat")),
                ("price", models.PositiveIntegerField(verbose_name="Narx (so'm)")),
                ("box", models.PositiveSmallIntegerField(blank=True, choices=[(1, "1-boks"), (2, "2-boks"), (3, "3-boks")], null=True, verbose_name="Boks")),
                ("status", models.CharField(choices=[("waiting", "Navbatda"), ("washing", "Yuvilmoqda"), ("done", "Yakunlandi"), ("cancelled", "Bekor qilindi")], default="waiting", max_length=20, verbose_name="Holat")),
                ("is_free", models.BooleanField(default=False, verbose_name="Bepul yuvish")),
                ("appointment_at", models.DateTimeField(blank=True, null=True, verbose_name="Yozilish vaqti")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="Yaratildi")),
                ("finished_at", models.DateTimeField(blank=True, null=True, verbose_name="Yakunlandi")),
                ("employee", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="washes", to="apps.employee", verbose_name="Yuvuvchi")),
            ],
            options={"verbose_name": "Yuvish", "verbose_name_plural": "Yuvishlar", "ordering": ["-created_at"]},
        ),
    ]
