from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, authenticate, get_user_model,logout
from django.http import JsonResponse
from django.shortcuts import render, redirect
from .froms import CustomUserCreationForm, ApplyForm, AddApartmentForm, AddImageForm
from .models import Apartment,Image,User
from django.contrib import messages

def Home(request):
    if request.user.is_authenticated:
        return render(request,'Home.html',{'user':request.user})
    return render(request,'Home.html',{'user':0})


def Login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                if user.isBuyer:
                    return redirect('/buyer')
                else:
                    return redirect(f'/saller')
        return render(request, 'login.html', {'form': form})
    form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

def Register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('/login')
        else:
            return render(request, 'register.html', {'form': form})
    else:
        form = CustomUserCreationForm()
        return render(request, 'Register.html', {'form': form})

@login_required
def Buyer(request):
    if not request.user.isBuyer:
        return redirect('/')
    d = Apartment.objects.filter(status=False)
    if request.method == 'POST':
        city = request.POST.get('city')
        floor = request.POST.get('floor')
        price = request.POST.get('price')
        if city:
            d = d.filter(city=city)
        if floor:
            d = d.filter(floor__lte=floor)
        if price:
            d = d.filter(price__lte=price)
    apartments_with_images = []
    for apartment in d:
        images = apartment.image_set.all()
        apartments_with_images.append({
            'apartment': apartment,
            'images': images
        })
    data = {
        "apartments_with_images": apartments_with_images
    }
    return render(request, 'Buyer.html', data)

@login_required
def Apply(request, apartment_id):
    if not request.user.isBuyer:
        return redirect('/')
    apartment = Apartment.objects.filter(id=apartment_id).first()
    if request.method == 'POST':
        form = ApplyForm(request.POST)
        if form.is_valid():
            form.instance.apartment = apartment
            form.instance.user = request.user
            form.save()
            messages.success(request, 'ההודעה נשלחה בהצלחה!')
        else:
            messages.error(request, 'הייתה שגיאה בהגשת הטופס, אנא נסה שוב.')
    else:
        form = ApplyForm()
    return render(request, 'Apply.html', {'form': form, 'apartment_id': apartment_id})

@login_required
def Saller(request):
    if request.user.isBuyer:
        return redirect('/')
    user = get_user_model().objects.get(id=request.user.id)
    d = Apartment.objects.filter(user=user).prefetch_related('image_set', 'apply_set')
    apartments_with_images_and_applys = []
    for apartment in d:
        images = apartment.image_set.all()
        applys = apartment.apply_set.all()
        apartments_with_images_and_applys.append({
            'apartment': apartment,
            'images': images,
            'applys': applys,
        })
    data = {
        "apartments_with_images_and_applys": apartments_with_images_and_applys,
    }
    return render(request, 'Saller.html', data)

@login_required
def AddApartment(request):
    if request.user.isBuyer:
        return redirect('/')
    if request.method == 'POST':
        formImage = AddImageForm(request.POST, request.FILES)
        form = AddApartmentForm(request.POST)
        user = request.user
        if form.is_valid():
            form.status = False
            apartment = form.save(commit=False)
            apartment.user = user
            apartment.brokerageFree = 0
            apartment.save()
            if 'image' in request.FILES:
                images = request.FILES.getlist('image')
                for img in images:
                    image_instance = Image(apartment=apartment, image=img)
                    image_instance.save()
            return redirect(f'/saller')
    else:
        form = AddApartmentForm()
        formImage = AddImageForm()
    return render(request, 'AddApartment.html', {'form': form, 'formImage': formImage})


@login_required
def Update_status(request, apartment_id):
    if request.user.isBuyer:
        return redirect('/')
    try:
        apartment = Apartment.objects.get(id=apartment_id)
        apartment.status = True
        if apartment.isMediation:
            apartment.brokerageFree = apartment.price * 0.01
        apartment.save()
        return redirect('/saller')

    except Apartment.DoesNotExist:
        return JsonResponse({'error': 'Apartment not found'}, status=404)

def LogOut(request):
    logout(request)
    return redirect('/')
