from django import forms


class TaskForm(forms.Form):
    title = forms.CharField(max_length=200, label='Заголовок')
    text = forms.CharField(widget=forms.Textarea(attrs={'rows': 3}), label='Текст')
    start_date = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'}),
        label='Дата начала',
    )
    end_date = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'}),
        label='Дата завершения',
    )
