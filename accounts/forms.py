from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import CustomUser

ALLOWED_IMAGE_TYPES = ['image/jpeg', 'image/png', 'image/gif', 'image/webp', 'image/bmp']


class RegisterForm(UserCreationForm):
    first_name = forms.CharField(max_length=100, required=True, label='Full Name')
    email = forms.EmailField(required=True, label='Email Address')

    class Meta:
        model = CustomUser
        fields = ('first_name', 'username', 'email', 'password1', 'password2')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.first_name = self.cleaned_data['first_name']
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user


class LoginForm(AuthenticationForm):
    pass


class ProfilePictureForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ('profile_picture',)

    def clean_profile_picture(self):
        pic = self.cleaned_data.get('profile_picture')
        if pic and hasattr(pic, 'content_type'):
            if pic.content_type not in ALLOWED_IMAGE_TYPES:
                raise forms.ValidationError(
                    'Only image formats are allowed: jpeg, png, gif, webp.'
                )
        return pic
