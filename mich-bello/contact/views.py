from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from .forms import ContactForm
from portfolioo.models import Profile


from django.shortcuts import render, redirect
from django.core.mail import send_mail, BadHeaderError
from django.http import HttpResponse
from django.contrib import messages
from .models import ContactMessage
from .forms import ContactForm
from portfolioo.models import Profile
from django.conf import settings

def contact_view(request):
    profile = Profile.objects.first()
    
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            # Save to database
            contact_message = form.save()
            
            # Send email
            subject = f"Portfolio Contact: {contact_message.subject}"
            message = f"""
            New contact form submission from your portfolio website:
            
            Name: {contact_message.name}
            Email: {contact_message.email}
            Subject: {contact_message.subject}
            
            Message:
            {contact_message.message}
            
            ---
            This message was sent from your portfolio contact form.
            """
            
            try:
                # Send to your email
                send_mail(
                    subject,
                    message,
                    settings.DEFAULT_FROM_EMAIL,  # From email
                    [settings.CONTACT_EMAIL],     # To email (your email)
                    fail_silently=False,
                )
                
                messages.success(request, 'Thank you for your message! I will get back to you soon.')
                
            except BadHeaderError:
                messages.error(request, 'Invalid header found.')
            except Exception as e:
                # If email fails, still show success but log error
                messages.success(request, 'Thank you for your message! I will get back to you soon.')
                print(f"Email sending failed: {e}")
            
            return redirect('contact')
    else:
        form = ContactForm()
    
    return render(request, 'contact/contact.html', {'form': form})


