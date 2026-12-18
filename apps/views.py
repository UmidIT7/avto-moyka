from decimal import Decimal

from django.contrib import messages
from django.db import transaction
from django.db.models import Q, Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.dateparse import parse_datetime
from django.utils import timezone

from .models import Employee, LoyaltyCard, Wash

PRICES = {
    "simple": {"sedan": 30000, "crossover": 40000, "van": 35000},
    "complex": {"sedan": 50000, "crossover": 60000, "van": 55000},
    "interior": {"sedan": 25000, "crossover": 30000, "van": 30000},
}


def dashboard(request):
    today = timezone.localdate()
    washes = Wash.objects.filter(
        Q(created_at__date=today) | Q(appointment_at__date=today)
    ).select_related("employee").distinct()
    completed = Wash.objects.filter(status="done", finished_at__date=today)
    revenue = completed.aggregate(total=Sum("price"))["total"] or 0
    commissions = []
    for employee in Employee.objects.filter(active=True):
        amount = sum((Decimal(w.price) * employee.commission_percent / 100 for w in completed.filter(employee=employee)), Decimal(0))
        commissions.append({"employee": employee, "amount": amount})
    return render(request, "apps/dashboard.html", {
        "today": today, "washes": washes, "waiting": washes.filter(status="waiting").count(),
        "completed_count": completed.count(),
        "revenue": revenue, "commissions": commissions, "employees": Employee.objects.filter(active=True),
        "prices": PRICES,
        "loyalty_cards": LoyaltyCard.objects.order_by("-free_washes", "customer_name")[:8],
    })


@transaction.atomic
def add_wash(request):
    if request.method != "POST":
        return redirect("dashboard")
    try:
        customer_name = request.POST.get("customer_name", "").strip()
        if not customer_name:
            raise ValueError("Mijoz ismi kiritilishi kerak.")
        phone = request.POST.get("phone", "").strip()
        card = LoyaltyCard.objects.select_for_update().filter(phone=phone).first() if phone else None
        free = bool(request.POST.get("is_free"))
        if free and (not card or card.free_washes < 1):
            messages.error(request, "Bu mijozda bepul yuvish mavjud emas.")
            return redirect("dashboard")
        service = request.POST["service"]
        car = request.POST["car_type"]
        if service not in PRICES or car not in PRICES[service]:
            raise ValueError("Xizmat yoki mashina turi noto‘g‘ri.")
        employee = Employee.objects.get(pk=request.POST["employee"], active=True)
        box_value = request.POST.get("box", "")
        box = int(box_value) if box_value else None
        if box is not None and box not in (1, 2, 3):
            raise ValueError("Boks 1, 2 yoki 3 bo‘lishi kerak.")
        appointment_value = request.POST.get("appointment_at", "")
        appointment = parse_datetime(appointment_value) if appointment_value else None
        if appointment_value and appointment is None:
            raise ValueError("Yozilish vaqti noto‘g‘ri.")
        if appointment and timezone.is_naive(appointment):
            appointment = timezone.make_aware(appointment)
        price = 0 if free else PRICES[service][car]
        Wash.objects.create(customer_name=customer_name, phone=phone,
                            plate=request.POST.get("plate", "").strip(), service=service,
                            car_type=car, price=price, employee=employee,
                            box=box, appointment_at=appointment,
                            is_free=free)
        if phone:
            card, _ = LoyaltyCard.objects.get_or_create(phone=phone)
            card.customer_name = customer_name
            if free:
                card.free_washes -= 1
            card.save()
        messages.success(request, "Mijoz navbatga qo‘shildi.")
    except (KeyError, ValueError, Employee.DoesNotExist):
        messages.error(request, "Ma’lumotlarni tekshirib, qayta kiriting.")
    return redirect("dashboard")


@transaction.atomic
def update_wash(request, wash_id):
    if request.method != "POST":
        return redirect("dashboard")
    wash = get_object_or_404(Wash.objects.select_for_update(), pk=wash_id)
    new_status = request.POST.get("status")
    if new_status not in dict(Wash.STATUS_CHOICES):
        messages.error(request, "Holat noto‘g‘ri.")
        return redirect("dashboard")
    was_done = wash.status == "done"
    was_ever_finished = wash.finished_at is not None
    wash.status = new_status
    if new_status == "done" and not was_done and not was_ever_finished:
        wash.finished_at = timezone.now()
    wash.save()
    if new_status == "done" and not was_done and not was_ever_finished and wash.phone:
        card, _ = LoyaltyCard.objects.get_or_create(phone=wash.phone)
        card.customer_name = wash.customer_name
        if not wash.is_free:
            card.paid_washes += 1
            if card.paid_washes >= 5:
                card.paid_washes -= 5
                card.free_washes += 1
                messages.success(request, f"{wash.customer_name} uchun 1 ta bepul yuvish berildi!")
        card.save()
    messages.success(request, "Navbat holati yangilandi.")
    return redirect("dashboard")
