from django.shortcuts import redirect
from django.urls import reverse

class LanguageSelectionMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Check if the user has already set a language
        if not request.session.get('language_set'):
            # Get the path the user is trying to access
            current_path = request.path_info

            # List of paths that do not require language selection
            allowed_paths = [
                reverse('select_language'),
                # Add the URL for setting the language to avoid redirect loops
                # We use a startswith check because the URL has a parameter
            ]

            # If the user is not trying to access an allowed page, redirect them
            if not current_path in allowed_paths and not current_path.startswith('/set-lang/'):
                return redirect('select_language')

        response = self.get_response(request)
        return response