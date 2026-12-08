from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("accounts", "0001_initial"),
    ]

    operations = [
        migrations.AddField(
            model_name="userprofile",
            name="country",
            field=models.CharField(blank=True, max_length=100),
        ),
        migrations.AddField(
            model_name="userprofile",
            name="interests",
            field=models.CharField(blank=True, max_length=300),
        ),
        migrations.AddField(
            model_name="userprofile",
            name="preferred_budget",
            field=models.CharField(blank=True, max_length=50),
        ),
        migrations.AddField(
            model_name="userprofile",
            name="travel_style",
            field=models.CharField(blank=True, max_length=50),
        ),
    ]
