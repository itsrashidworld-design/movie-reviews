from django import forms
from .models import Review


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['author', 'rating', 'comment']
        widgets = {
            'comment': forms.Textarea(attrs={'rows':4}),
        }


from .models import Movie


class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = ['title', 'description', 'release_date']
        widgets = {
            'description': forms.Textarea(attrs={'rows':4}),
            'release_date': forms.DateInput(attrs={'type': 'date'}),
        }
