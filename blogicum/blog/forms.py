from django import forms
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.utils import timezone

from .models import Comment, Post

User = get_user_model()


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        exclude = ('author', 'is_hidden_by_admin')
        widgets = {
            'pub_date': forms.DateTimeInput(
                attrs={'type': 'datetime-local'},
                format='%Y-%m-%dT%H:%M',
            )
        }

    def clean_pub_date(self):
        pub_date = self.cleaned_data['pub_date']
        if pub_date and pub_date < timezone.now():
            raise ValidationError(
                'Нельзя опубликовать пост в прошлом. '
                'Укажите текущую дату/время или дату в будущем.'
            )
        return pub_date


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('text',)


class UserEditForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'username', 'email')