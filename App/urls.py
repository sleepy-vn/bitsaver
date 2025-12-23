"""
URL configuration for DjangoProject1 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path
from . import views

urlpatterns = [
    path('', views.expense_list, name='expense-list'),
    path('create/', views.expense_create, name='expense-create'),
    path('update/<int:pk>/', views.expense_update, name='expense-update'),
    path('delete/<int:pk>/', views.expense_delete, name='expense-delete'),
    path('report/', views.expense_report, name='expense-report'),
    path('settings/', views.settings_view, name='settings'),
    path('budgets/', views.budget_list, name='budget-list'),
    path('budgets/create/', views.budget_create, name='budget-create'),
    path('history/', views.purchase_history_chart, name='purchase-history'),

]
