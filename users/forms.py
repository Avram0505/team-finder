from django import forms
from django.contrib.auth import authenticate
from .models import User


class RegisterForm(forms.Form):
    name = forms.CharField(max_length=100, label='Имя')
    surname = forms.CharField(max_length=100, label='Фамилия')
    email = forms.EmailField(label='Email')
    password = forms.CharField(widget=forms.PasswordInput, label='Пароль')

    def clean_email(self):
        email = self.cleaned_data['email']
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('Пользователь с таким email уже существует')
        return email

    def save(self):
        data = self.cleaned_data
        return User.objects.create_user(
            email=data['email'],
            password=data['password'],
            name=data['name'],
            surname=data['surname'],
        )


class LoginForm(forms.Form):
    email = forms.EmailField(label='Email')
    password = forms.CharField(widget=forms.PasswordInput, label='Пароль')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._user = None

    def clean(self):
        data = super().clean()
        email = data.get('email')
        password = data.get('password')
        if email and password:
            user = authenticate(username=email, password=password)
            if user is None:
                raise forms.ValidationError('Неверный email или пароль')
            self._user = user
        return data

    def get_user(self):
        return self._user


class EditProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['name', 'surname', 'about', 'phone', 'github_url', 'avatar']
        labels = {
            'name': 'Имя',
            'surname': 'Фамилия',
            'about': 'О себе',
            'phone': 'Телефон',
            'github_url': 'GitHub',
            'avatar': 'Аватар',
        }
        widgets = {
            'about': forms.Textarea(attrs={'rows': 4}),
        }


class ChangePasswordForm(forms.Form):
    old_password = forms.CharField(widget=forms.PasswordInput, label='Текущий пароль')
    new_password1 = forms.CharField(widget=forms.PasswordInput, label='Новый пароль')
    new_password2 = forms.CharField(widget=forms.PasswordInput, label='Подтвердите новый пароль')

    def __init__(self, user, *args, **kwargs):
        self.user = user
        super().__init__(*args, **kwargs)

    def clean_old_password(self):
        old_pw = self.cleaned_data['old_password']
        if not self.user.check_password(old_pw):
            raise forms.ValidationError('Неверный текущий пароль')
        return old_pw

    def clean(self):
        data = super().clean()
        p1 = data.get('new_password1')
        p2 = data.get('new_password2')
        if p1 and p2 and p1 != p2:
            raise forms.ValidationError('Пароли не совпадают')
        return data

    def save(self):
        self.user.set_password(self.cleaned_data['new_password1'])
        self.user.save()
