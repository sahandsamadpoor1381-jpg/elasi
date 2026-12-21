from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="WholesaleApplication",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=120)),
                ("mobile", models.CharField(db_index=True, max_length=11)),
                ("business_type", models.CharField(choices=[("parts_store", "Parts store"), ("repair_shop", "Repair shop"), ("fleet", "Service fleet"), ("distributor", "Distributor")], max_length=20)),
                ("city", models.CharField(max_length=80)),
                ("monthly_volume", models.CharField(choices=[("under_50", "Under 50 million Toman"), ("50_200", "50–200 million Toman"), ("over_200", "Over 200 million Toman"), ("undecided", "Undecided")], max_length=20)),
                ("status", models.CharField(choices=[("new", "New"), ("reviewing", "Reviewing"), ("contacted", "Contacted"), ("approved", "Approved"), ("rejected", "Rejected")], default="new", max_length=12)),
                ("internal_note", models.TextField(blank=True)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
            options={"verbose_name": "Wholesale application", "verbose_name_plural": "Wholesale applications", "ordering": ("-created_at",)},
        ),
    ]
