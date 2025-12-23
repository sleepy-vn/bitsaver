from django.db import models

# Create your models here.

from django.db import models

# Main table for the app is the Expense Table

# | Field       | Type         | Description                               |
# |-------------|--------------|-------------------------------------------|
# | id          | Integer PK   | Unique ID                                 |
# | title       | String       | Expense name/description                  |
# | amount      | Float        | Expense amount                            |
# | date        | Float        | Date of the expense                       |
# | category    | String       | Category (pulled directly from DB)        |
# | description | Text         | Optional text notes                       |

class Expense(models.Model):
    CATEGORY_CHOICES = [
        ('travel', 'Travel'),
        ('groceries', 'Groceries'),
        ('misc', 'Miscellaneous'),
        ('outside food', 'Outside Food'),
        ('bills', 'Bills'), # this includes rent, utilities, internet, cable
        ('fun', 'Fun'),
        ('tuition', 'Tuition'),
        ('hobbies', 'Hobbies'),
        ('subscriptions', 'Subscriptions'), # netflix, spotify, amazon prime etc.
    ]
    title = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    description = models.TextField(blank=True)

    # there are three different indexes for the different types of reports
    # the date is a clustered index optimal for date range queries and month groupings in purchase-history
    # amount is an unclustered index
    # category is a hash index (there are 8 buckets)
    class Meta:
        indexes = [
            models.Index(fields=['category'], name='category_index'),
            models.Index(fields=['amount'], name='amount_index'),
            models.Index(fields=['date'], name='date_index')
        ]

    def __str__(self):
        return f"{self.title} - {self.amount} ({self.category})"

# For now, there are only two settings

# | Field       | Type         | Description                |
# |-------------|--------------|----------------------------|
# | id          | Integer PK   | Unique settings record     |
# | theme_color | String       | Color for UI               |
# | font_size   | IntegerChar  | Font size                  |

class UserSetting(models.Model):
    # Goal was to make an app with a pixel art style logo, so I thought these colors would be best for now
    THEME_CHOICES = [
        ('primary', 'Blue'),
        ('dark', 'Dark'),
        ('success', 'Green'),
        ('info', 'Cyan'),
    ]
    theme_color = models.CharField(max_length=10, choices=THEME_CHOICES, default='primary')
    font_size = models.IntegerField(default=16)  # in px

    def __str__(self):
        return f"{self.theme_color}, {self.font_size}px"

# Budget feature for the user to create and track budget
# Dynamically implemented a budget chart

# | Field      | Type         | Description            |
# |------------|--------------|------------------------|
# | id         | Integer PK   | Unique budget ID       |
# | title      | String       | Budget title           |
# | amount     | Float        | Budget amount          |
# | start_date | DateTime     | Start date             |
# | end_date   | DateTime     | End date               |

class Budget(models.Model):
    title = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    start_date = models.DateField()
    end_date = models.DateField()

    def __str__(self):
        return f"{self.title} (${self.amount})"

