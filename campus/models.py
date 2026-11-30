from django.db import models

class Mess(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class MenuItem(models.Model):
    MEAL_TYPES = [
        ('breakfast', 'Breakfast'),
        ('lunch', 'Lunch'),
        ('dinner', 'Dinner'),
    ]

    DAYS = [
        ('Monday', 'Monday'),
        ('Tuesday', 'Tuesday'),
        ('Wednesday', 'Wednesday'),
        ('Thursday', 'Thursday'),
        ('Friday', 'Friday'),
        ('Saturday', 'Saturday'),
        ('Sunday', 'Sunday'),
    ]

    mess = models.ForeignKey(Mess, on_delete=models.CASCADE, related_name='menu_items')
    day = models.CharField(max_length=20, choices=DAYS)
    meal_type = models.CharField(max_length=20, choices=MEAL_TYPES)
    dish_name = models.CharField(max_length=100)
    calories = models.PositiveIntegerField()
    is_veg = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.dish_name


class Complaint(models.Model):
    CATEGORY_CHOICES = [
        ('food_quality', 'Food Quality'),
        ('hygiene', 'Hygiene'),
        ('service', 'Service'),
        ('other', 'Other'),
    ]

    STATUS_CHOICES = [
        ('open', 'Open'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
    ]

    student = models.ForeignKey('auth.User',on_delete=models.CASCADE,related_name='complaints')
    mess = models.ForeignKey(Mess,on_delete=models.CASCADE, related_name='complaints')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    status = models.CharField(max_length=20,choices=STATUS_CHOICES,default='open')
    description = models.TextField()
    rating = models.PositiveSmallIntegerField(choices=[(1, 1), (2, 2), (3, 3), (4, 4), (5, 5)] )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.category


class Rating(models.Model):
    user = models.ForeignKey('auth.User',on_delete=models.CASCADE,related_name='ratings')
    menu_item = models.ForeignKey(MenuItem,on_delete=models.CASCADE, related_name='ratings')
    score = models.PositiveIntegerField()
    review_text = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.score)
