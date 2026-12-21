# واردکردن کاتالوگ قطعات خودرو

فرمان `import_auto_catalog` فایل CSV با کدگذاری UTF-8 یا UTF-8-SIG می‌گیرد. ابتدا همیشه با `--dry-run` اعتبارسنجی کنید؛ سپس نسخه‌ی بدون dry-run را اجرا کنید.

```bash
cd backend
python manage.py import_auto_catalog /path/to/catalog.csv --dry-run
python manage.py import_auto_catalog /path/to/catalog.csv
```

## ستون‌های اجباری

| ستون | توضیح |
|---|---|
| `category_name` | نام دسته‌بندی |
| `category_slug` | شناسه‌ی یکتای دسته‌بندی، مثل `brakes` |
| `product_name` | نام قابل‌نمایش قطعه |
| `product_slug` | شناسه‌ی یکتای صفحه‌ی محصول |
| `sku` | کد یکتای تنوع/قطعه |
| `price_toman` | قیمت هر واحد به تومان؛ در CSV با ارقام فارسی یا لاتین قابل قبول است |

## ستون‌های اختیاری

`short_description`, `description`, `manufacturer`, `oem_code`, `barcode`, `quality_grade`, `package_quantity`, `package_unit`, `warranty_months`, `compare_at_toman`, `stock`, `status`, `is_featured`, `vehicle_make_slug`, `vehicle_model_slug`, `trim_name`, `year_from`, `year_to`, `engine_code`, `fitment_note`, `fitment_verified`.

- هر ردیف یک SKU و حداکثر یک فیتمنت خودرو است. برای SKUای که به چند خودرو می‌خورد، ردیف SKU را برای هر فیتمنت تکرار کنید؛ SKU تکراری به‌روزرسانی می‌شود، تکثیر نمی‌شود.
- `vehicle_make_slug` و `vehicle_model_slug` باید جفت باشند و در فهرست خودروها وجود داشته باشند. تیپ نامعتبر باعث رد همان ردیف می‌شود.
- `stock` موجودی کل جدید است، نه تعدیل؛ مقدار کمتر از موجودی رزروشده پذیرفته نمی‌شود. برای ثبت‌های روزمره‌ی انبار از ابزارهای مدیریت موجودی استفاده کنید.
- قیمت‌ها در فایل تومان‌اند و به ریال در دیتابیس تبدیل می‌شوند.
- تصویر کالا را پس از ورود، از پنل مدیریت محصول اضافه کنید؛ فرمان CSV تصویر را وارد نمی‌کند.
- فرمان هر ردیف را مستقل اعتبارسنجی می‌کند، خطاها را با شماره‌ی ردیف گزارش می‌دهد و در صورت وجود ردیف نامعتبر در پایان با کد خطا متوقف می‌شود.
