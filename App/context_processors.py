from .models import UserSetting

# Settings setup where users can change theme and font size (for Now)
def user_settings(request):
    # Get the user's settings (assuming only one, with pk=1)
    try:
        setting = UserSetting.objects.get(pk=1)
    except UserSetting.DoesNotExist:
        setting = None
    return {
        'theme_color': setting.theme_color if setting else 'primary',
        'font_size': setting.font_size if setting else 16,
    }
