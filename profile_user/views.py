from django.shortcuts import render, redirect
from games.models import UserProfile

# Create your views here.

def profile_user(request):
    if not request.user.is_authenticated:
        return redirect('login')

    user = request.user
    profile, created = UserProfile.objects.get_or_create(user=user)

    if request.method == "POST":
        user.first_name = request.POST.get('first_name', '')
        user.last_name = request.POST.get('last_name', '')
        user.save()

        profile.middle_name = request.POST.get('middle_name', '')
        profile.save()

        return redirect('profile_user')

    return render(request, 'profile_user/profile_user.html', {
        'profile': profile,
        'user': user
    })