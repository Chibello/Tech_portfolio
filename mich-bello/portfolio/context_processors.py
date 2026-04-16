from ..contact.models import Profile

def profile_data(request):
    profile = Profile.objects.first()
    return {'profile': profile}
