from django.shortcuts import render, redirect

def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        # Check if any field is empty
        if not email or not password:
            error_message = "Email aur password dono required hain."
            return render(request, 'UserAuth/login.html', {'error': error_message})

        # For now, just printing values (you can add real authentication here)
        print(f"Email: {email}")
        print(f"Password: {password}")

        # Redirect to index if both fields are filled
        return redirect('index')  # Make sure 'index' is in your urls.py

    # If GET request, just render the login page
    return render(request, 'UserAuth/login.html')


def index_view(request):
    return render(request, 'UserAuth/index.html')
