###from ..contact.models import Profile
#from contact.models import Profile  # if your app is named "contact"
from .models import Profile 

def profile_data(request):
    """
    Makes profile data available to all templates
    """
    profile = Profile.objects.first()
    return {'profile': profile}



def profile_data(request):
    profile = Profile.objects.first()
    return {'profile': profile}
