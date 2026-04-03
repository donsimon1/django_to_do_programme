import sweetify
from django.shortcuts import render, redirect


def home(request):
    return render(request, 'home.html')


def show_toast(request):
    if request.method == "POST":
        name = request.POST.get("name")

        if not name:
            sweetify.toast(request, "Name is required!",
                           icon="error", timer=3000)
            return redirect('home')

        sweetify.toast(request, f"Welcome {name} 🎉", icon="success")
        return redirect('home')

    return redirect('home')
