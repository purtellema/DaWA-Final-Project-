# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class Genres(models.Model):
    genre_id = models.AutoField(primary_key=True)
    genre_name = models.CharField(unique=True, max_length=50)

    class Meta:
        managed = False
        db_table = 'genres'


class Ratings(models.Model):
    rating_id = models.AutoField(primary_key=True)
    user = models.ForeignKey('Users', models.DO_NOTHING)
    season = models.ForeignKey('Seasons', models.DO_NOTHING)
    score = models.IntegerField()
    review_text = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'ratings'
        unique_together = (('user', 'season'),)


class Seasons(models.Model):
    season_id = models.AutoField(primary_key=True)
    show = models.ForeignKey('Shows', models.DO_NOTHING)
    season_number = models.IntegerField()
    episode_count = models.IntegerField()
    first_aired = models.DateField(blank=True, null=True)
    last_aired = models.DateField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'seasons'
        unique_together = (('show', 'season_number'),)


class Shows(models.Model):
    show_id = models.AutoField(primary_key=True)
    show_name = models.CharField(max_length=150)
    genre = models.ForeignKey(Genres, models.DO_NOTHING)
    first_aired = models.DateField(blank=True, null=True)
    last_aired = models.DateField(blank=True, null=True)
    rating_count = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'shows'


class Users(models.Model):
    user_id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    dob = models.DateField()
    email = models.CharField(unique=True, max_length=100)
    favorite_genre = models.ForeignKey(Genres, models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'users'
