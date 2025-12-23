from django.shortcuts import render, redirect, get_object_or_404
from .models import Expense
from .forms import ExpenseForm
from .forms import UserSettingForm
from .models import UserSetting
from .models import Budget
from .forms import BudgetForm
from django.db import transaction

# Dynamically means that it should automatically update in the respective table
# without having to hard code any of the values

# All filtering uses Django ORM with parameter binding (no string concatenation),
# which internally uses prepared statements and protects against SQL injections.


# Render the expense list table
def expense_list(request):
    expenses = Expense.objects.all()
    return render(request, 'expense_list.html', {'expenses': expenses})

@transaction.atomic
def expense_create(request):
    # Creates a new expense now as a single atomic transaction
    # If it fails, the expense creation is rolled back
    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        if form.is_valid():
            form.save()
            # Rollback test:
            # raise Exception("testing transaction rollback")
            # this exception guarantees that a new expense is not created unless
            # all the data from an expense is committed
            return redirect('expense-list')
    else:
        form = ExpenseForm()
    return render(request, 'expense_form.html', {'form': form})

# Update an expense dynamically
def expense_update(request, pk):
    expense = get_object_or_404(Expense, pk=pk)
    if request.method == 'POST':
        form = ExpenseForm(request.POST, instance=expense)
        if form.is_valid():
            form.save()
            return redirect('expense-list')
    else:
        form = ExpenseForm(instance=expense)
    return render(request, 'expense_form.html', {'form': form})

# Delete an expense dynamically
def expense_delete(request, pk):
    expense = get_object_or_404(Expense, pk=pk)
    if request.method == 'POST':
        expense.delete()
        return redirect('expense-list')
    return render(request, 'expense_confirm_delete.html', {'expense': expense})

# Generate the settings feature so users can change color and font size
def settings_view(request):
    setting, created = UserSetting.objects.get_or_create(pk=1)
    if request.method == 'POST':
        form = UserSettingForm(request.POST, instance=setting)
        if form.is_valid():
            form.save()
            return redirect('settings')
    else:
        form = UserSettingForm(instance=setting)
    return render(request, 'settings.html', {'form': form, 'setting': setting})

# Generate an expense report dynamically
def expense_report(request):
    expenses = Expense.objects.all()
    category = request.GET.get('category')
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')
    sort_by = request.GET.get('sort_by')

    if category:
        expenses = expenses.filter(category=category)
    if start_date and end_date:
        expenses = expenses.filter(date__range=[start_date, end_date])

    # Sorting logic
    if sort_by == 'date_asc':
        expenses = expenses.order_by('date')
    elif sort_by == 'date_desc':
        expenses = expenses.order_by('-date')
    elif sort_by == 'amount_asc':
        expenses = expenses.order_by('amount')
    elif sort_by == 'amount_desc':
        expenses = expenses.order_by('-amount')

    categories = Expense.objects.values_list('category', flat=True).distinct()
    return render(request, 'expense_report.html', {
        'expenses': expenses,
        'categories': categories,
    })

# Generate a budget for the user to track over time (monthly)
def budget_list(request):
    budgets = Budget.objects.all()
    return render(request, 'budget_list.html', {'budgets': budgets})

# Create a budget for the user to track
@transaction.atomic
def budget_create(request):
    # Creates a budget as a single atomic transaction
    # If it fails, the budget creation is rolled back
    if request.method == 'POST':
        form = BudgetForm(request.POST)
        if form.is_valid():
            form.save()
            # Rollback test:
            # raise Exception("testing transaction rollback")
            # this exception guarantees that a new expense is not created unless
            # all the data from a budget object is committed
            return redirect('budget-list')
    else:
        form = BudgetForm()
    return render(request, 'budget_form.html', {'form': form})

# Generate a purchase history chart dynamically from the Expense table
def purchase_history_chart(request):
    # Group by month or week, compute totals
    from django.db.models import Sum
    from django.db.models.functions import TruncMonth

    expenses = (Expense.objects
                .annotate(month=TruncMonth('date'))
                .values('month')
                .annotate(total=Sum('amount'))
                .order_by('month'))
    labels = [e['month'].strftime('%Y-%m') for e in expenses]
    data = [float(e['total']) for e in expenses]
    return render(request, "purchase_history_chart.html", {"labels": labels, "data": data})
