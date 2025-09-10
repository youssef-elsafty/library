from django.shortcuts import render, redirect, get_object_or_404
from .models import Book, Category, Notification
from .forms import BookForm, CategoryForm
from django.db.models import Q, ProtectedError
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.utils.translation import activate, gettext_lazy as _

# ==============================
# الصفحة الرئيسية (Dashboard)
# ==============================
@login_required(login_url='login')
def index(request):
    if request.method == 'POST':
        # التحقق إذا كان الطلب لإضافة كتاب
        if 'add_book' in request.POST:
            add_book_form = BookForm(request.POST, request.FILES)
            if add_book_form.is_valid():
                book = add_book_form.save()
                notification_message = _("A new book has been added: %(book_name)s") % {'book_name': book.name_book}
                Notification.objects.create(message=notification_message)
                messages.success(request, _("Book '%(book_name)s' added successfully.") % {'book_name': book.name_book})
                return redirect('index')

        # التحقق إذا كان الطلب لإضافة فئة
        elif 'add_category' in request.POST:
            category_add_form = CategoryForm(request.POST)
            if category_add_form.is_valid():
                category = category_add_form.save()
                messages.success(request, _("Category '%(category_name)s' added successfully.") % {'category_name': category.name})
                return redirect('index')

    all_books = Book.objects.all()
    book_count = all_books.count()
    total_value = sum(book.price for book in all_books if book.price is not None)
    
    context = {
        "books": all_books,
        "categories": Category.objects.all(),
        "book_count": book_count,
        "total_value": total_value,
        'form': BookForm(),
        'form_cat': CategoryForm(),
    }
    return render(request, "pages/index.html", context)


# ==============================
# صفحة عرض الكتب (مع بحث)
# ==============================
@login_required(login_url='login')
def books(request):
    if request.method == 'POST':
        if 'add_category' in request.POST:
            category_add_form = CategoryForm(request.POST)
            if category_add_form.is_valid():
                category = category_add_form.save()
                messages.success(request, _("Category '%(category_name)s' added successfully.") % {'category_name': category.name})
                return redirect('books')

    queryset = Book.objects.all().order_by('-id')
    
    search_query = request.GET.get('q')
    if search_query:
        queryset = queryset.filter(
            Q(name_book__icontains=search_query) |
            Q(name_author__icontains=search_query)
        )

    category_query = request.GET.get('category')
    if category_query and category_query.isdigit():
        queryset = queryset.filter(category__id=category_query)

    paginator = Paginator(queryset, 9)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'books': page_obj,
        'categories': Category.objects.all(),
        'form_cat': CategoryForm(),
    }
    return render(request, 'pages/books.html', context)


# ==============================
# تعديل كتاب
# ==============================
@login_required(login_url='login')
def update(request, id):
    book_instance = get_object_or_404(Book, id=id)
    if request.method == 'POST':
        book_form = BookForm(request.POST, request.FILES, instance=book_instance)
        if book_form.is_valid():
            book_form.save()
            messages.success(request, _("Book information updated successfully."))
            return redirect('books')
    else:
        book_form = BookForm(instance=book_instance)

    context = {
        'form': book_form,
    }
    return render(request, 'pages/update.html', context)


# ==============================
# حذف كتاب
# ==============================
@login_required(login_url='login')
def delete(request, id):
    book_to_delete = get_object_or_404(Book, id=id)
    if request.method == 'POST':
        book_name = book_to_delete.name_book
        book_to_delete.delete()
        messages.warning(request, _("Book '%(book_name)s' deleted successfully.") % {'book_name': book_name})
        return redirect('books')
    return render(request, 'pages/delete.html', {'book': book_to_delete})


# ==============================
# تسجيل الدخول
# ==============================
def login_view(request):
    if request.user.is_authenticated:
        return redirect('index')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, _("Welcome back, %(username)s 👋") % {'username': user.username})
            return redirect('index')
        else:
            messages.error(request, _("Incorrect username or password ❌"))

    return render(request, 'auth/login.html')


# ==============================
# تسجيل مستخدم جديد
# ==============================
def register_view(request):
    if request.user.is_authenticated:
        return redirect('index')

    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')

        if password != password2:
            messages.error(request, _("Passwords do not match ❌"))
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, _("This username already exists ❌"))
            return redirect('register')

        user = User.objects.create_user(username=username, email=email, password=password)
        login(request, user)
        messages.success(request, _("Your account has been registered successfully ✅ Welcome, %(username)s 👋") % {'username': user.username})
        return redirect('index')

    return render(request, 'auth/register.html')


# ==============================
# تسجيل الخروج
# ==============================
def logout_view(request):
    logout(request)
    messages.info(request, _("You have been logged out successfully ✅"))
    return redirect('login')


# ==============================
# حذف فئة
# ==============================
@login_required(login_url='login')
def delete_category(request, id):
    category_to_delete = get_object_or_404(Category, id=id)
    if request.method == 'POST':
        try:
            category_name = category_to_delete.name
            category_to_delete.delete()
            messages.warning(request, _("Category '%(category_name)s' deleted successfully.") % {'category_name': category_name})
            return redirect('index')
        except ProtectedError:
            messages.error(request, _("Cannot delete category '%(category_name)s' because it contains associated books.") % {'category_name': category_to_delete.name})
            return redirect('delete_category', id=id)
    
    context = {
        'category': category_to_delete
    }
    return render(request, 'pages/delete_category.html', context)


# ==============================
# دالة تحديد اللغة والتوجيه
# ==============================
def set_language_and_redirect(request, lang_code):
    """
    Sets the language in the session and marks that the user has made a choice,
    then redirects them to the login page.
    """
    request.session['django_language'] = lang_code
    activate(lang_code)
    request.session['language_set'] = True
    # This line redirects to the 'login' page as requested.
    return redirect('login')