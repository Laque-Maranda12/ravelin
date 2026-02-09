from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.contrib import messages
from .models import Product, Category, Request

def product_list(request):
    category_id = request.GET.get("category", "")
    price = request.GET.get("price", "")          # new
    avail = request.GET.get("avail", "")          # new

    qs = Product.objects.select_related("category").all().order_by("-created_at")

    if category_id:
        qs = qs.filter(category_id=category_id)

    # Ценовые диапазоны
    if price == "1":
        qs = qs.filter(price__lt=25000)
    elif price == "2":
        qs = qs.filter(price__gte=25000, price__lte=40000)
    elif price == "3":
        qs = qs.filter(price__gt=40000)

    # Наличие
    if avail in ("in", "out"):
        qs = qs.filter(is_available=avail)

    paginator = Paginator(qs, 6)
    page_obj = paginator.get_page(request.GET.get("page"))

    return render(request, "catalog/product_list.html", {
        "categories": Category.objects.all(),
        "category_id": category_id,
        "price": price,
        "avail": avail,
        "page_obj": page_obj,
    })


def product_detail(request, pk: int):
    product = get_object_or_404(Product, pk=pk)
    return render(request, "catalog/product_detail.html", {"product": product})

def request_form(request):
    products = Product.objects.all().order_by("name")
    return render(request, "catalog/request_form.html", {"products": products})

def request_check(request):
    products = Product.objects.all().order_by("name")

    name = request.POST.get("name", "").strip()
    phone = request.POST.get("phone", "").strip()
    email = request.POST.get("email", "").strip()
    product_id = request.POST.get("product_id", "").strip()
    comment = request.POST.get("comment", "").strip()

def about(request):
    return render(request, "catalog/about.html")

def contacts(request):
    return render(request, "catalog/contacts.html")

    errors = []
    if not phone:
        errors.append("Телефон")
    if not email:
        errors.append("Email")
    if not product_id:
        errors.append("Модель")

    if errors:
        return render(request, "catalog/request_check.html", {
            "products": products,
            "data": {"name": name, "phone": phone, "email": email, "product_id": product_id, "comment": comment},
            "errors": errors,
        })

    product = get_object_or_404(Product, pk=product_id)
    Request.objects.create(
        name=name,
        phone=phone,
        email=email,
        comment=comment,
        product=product,
    )
    messages.success(request, "Заявка отправлена! Мы свяжемся с вами в ближайшее время.")
    return redirect("request_form")
