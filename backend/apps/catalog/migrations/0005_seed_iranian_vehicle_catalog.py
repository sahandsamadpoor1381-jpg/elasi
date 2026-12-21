from django.db import migrations


MAKES = [
    ("پژو", "peugeot", [("۲۰۶", "206", [("تیپ ۲", "TU3", 1380, 1400), ("تیپ ۵", "TU5", 1380, 1400)]), ("۲۰۷", "207", [("دنده‌ای", "TU5", 1389, 1403), ("اتوماتیک", "TU5P", 1395, 1403)]), ("پارس", "pars", [("XU7", "XU7", 1380, 1402), ("TU5", "TU5", 1385, 1403)]), ("۴۰۵", "405", [("GLX", "XU7", 1370, 1399)])]),
    ("ایران‌خودرو", "ikco", [("سمند LX", "samand-lx", [("XU7", "XU7", 1381, 1401), ("EF7", "EF7", 1388, 1402)]), ("دنا پلاس", "dena-plus", [("توربو", "EF7-TC", 1396, 1403)]), ("تارا", "tara", [("دنده‌ای", "TU5P", 1399, 1403), ("اتوماتیک", "TU5P", 1400, 1403)]), ("رانا پلاس", "runa-plus", [("TU5", "TU5", 1399, 1403)])]),
    ("سایپا", "saipa", [("پراید ۱۳۱", "pride-131", [("SE", "M13", 1389, 1399)]), ("تیبا ۲", "tiba-2", [("EX", "M15", 1393, 1401)]), ("ساینا S", "saina-s", [("دنده‌ای", "M15", 1399, 1403)]), ("شاهین", "shahin", [("G", "M15-TC", 1399, 1403)])]),
    ("پارس‌خودرو", "pars-khodro", [("کوئیک", "quick", [("S", "M15", 1397, 1403)]), ("اطلس", "atlas", [("G", "M15", 1402, 1403)]), ("پارس تندر", "pars-tondar", [("E2", "K4M", 1391, 1398)])]),
]


def seed_vehicles(apps, schema_editor):
    VehicleMake = apps.get_model("catalog", "VehicleMake")
    VehicleModel = apps.get_model("catalog", "VehicleModel")
    VehicleTrim = apps.get_model("catalog", "VehicleTrim")
    for make_name, make_slug, models in MAKES:
        make, _ = VehicleMake.objects.using(schema_editor.connection.alias).get_or_create(slug=make_slug, defaults={"name": make_name, "is_active": True})
        for model_name, model_slug, trims in models:
            vehicle_model, _ = VehicleModel.objects.using(schema_editor.connection.alias).get_or_create(make=make, slug=model_slug, defaults={"name": model_name, "is_active": True})
            for trim_name, engine, year_from, year_to in trims:
                VehicleTrim.objects.using(schema_editor.connection.alias).get_or_create(model=vehicle_model, name=trim_name, engine_code=engine, defaults={"year_from": year_from, "year_to": year_to, "is_active": True})


class Migration(migrations.Migration):
    dependencies = [("catalog", "0004_vehiclemake_vehiclemodel_vehicletrim_productfitment_and_more")]
    operations = [migrations.RunPython(seed_vehicles, migrations.RunPython.noop)]
