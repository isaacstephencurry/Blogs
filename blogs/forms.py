from django import forms

from .models import Blog_Title, Post

class Blog_Form(forms.ModelForm):
    class Meta:
        model = Blog_Title
        fields = ['text']
        labels = {'text':''}
        widgets = {'text': forms.TextInput(attrs={'class':'form-control'})}

class Post_Form(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['text']
        labels = {'text':''}
        widgets = {'text': forms.Textarea(attrs={'cols':80, 'class': 'custom-placeholder',
                                                 'placeholder':'Your post here',
                                                 'style': 'background-color: #2c2c2c; color: white' })}