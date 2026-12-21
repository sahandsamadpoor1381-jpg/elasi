from rest_framework import serializers

from .models import WholesaleApplication


_DIGITS = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789")


class WholesaleApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = WholesaleApplication
        fields = ("id", "name", "mobile", "business_type", "city", "monthly_volume", "created_at")
        read_only_fields = ("id", "created_at")

    def validate_mobile(self, value):
        value = value.translate(_DIGITS)
        value = "".join(character for character in value if character.isdigit() or character == "+")
        if value.startswith("+98"):
            value = "0" + value[3:]
        elif value.startswith("0098"):
            value = "0" + value[4:]
        elif value.startswith("98") and len(value) == 12:
            value = "0" + value[2:]
        if len(value) != 11 or not value.startswith("09") or not value.isdigit():
            raise serializers.ValidationError("شماره موبایل معتبر وارد کنید.")
        return value

    def validate_name(self, value):
        value = value.strip()
        if len(value) < 3:
            raise serializers.ValidationError("نام باید دست‌کم سه نویسه باشد.")
        return value

    def validate_city(self, value):
        value = value.strip()
        if len(value) < 2:
            raise serializers.ValidationError("نام شهر را وارد کنید.")
        return value
