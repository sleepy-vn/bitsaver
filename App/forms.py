from django import forms
from .models import Expense
from .models import UserSetting
from .models import Budget

class UserSettingForm(forms.ModelForm):
    class Meta:
        model = UserSetting
        fields = ['theme_color', 'font_size']


class ExpenseForm(forms.ModelForm):
    class Meta:
        model = Expense
        fields = ['title', 'amount', 'date', 'category', 'description']

class BudgetForm(forms.ModelForm):
    class Meta:
        model = Budget
        fields = ['title', 'amount', 'start_date', 'end_date']
