from django.shortcuts import render, redirect, get_object_or_404
from django.db import IntegrityError
from .models import ShortURL
from .forms import ShortURLForm

def index(request):
    """
    Shortener page view.
    Handles URL submission, avoids duplicates, and shows messages.
    """
    form = ShortURLForm()
    short_url = None
    message = None
    message_type = None  # 'success' or 'error'

    if request.method == 'POST':
        form = ShortURLForm(request.POST)
        if form.is_valid():
            original_url = form.cleaned_data['original_url']
            try:
                # Try to get existing URL or create a new one
                obj, created = ShortURL.objects.get_or_create(original_url=original_url)

                if created:
                    message = "URL shortened successfully!"
                    message_type = 'success'
                else:
                    message = "This URL already exists!"
                    message_type = 'error'

                # Always show the short URL
                short_url = request.build_absolute_uri(f"/shortener/{obj.short_code}")

            except IntegrityError:
                message = "Database error occurred. Please try again."
                message_type = 'error'
            except Exception as e:
                message = f"Unexpected error: {str(e)}"
                message_type = 'error'

    return render(request, 'shortener.html', {
        'form': form,
        'short_url': short_url,
        'message': message,
        'message_type': message_type
    })


def redirect_short_url(request, short_code):
    """
    Redirects the user from a short code to the original URL.
    Handles 404 if short code does not exist.
    """
    obj = get_object_or_404(ShortURL, short_code=short_code)
    return redirect(obj.original_url)
