from django.db import models


class Predict(models.Model):
    gender = models.CharField(max_length=10)
    race_ethnicity = models.CharField(max_length=50)
    parent_education = models.CharField(max_length=50)
    lunch = models.CharField(max_length=50)
    test_preparation = models.CharField(max_length=50)
    math_score = models.IntegerField()
    reading_score = models.IntegerField()



