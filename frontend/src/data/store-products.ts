export type StoreProduct = {
  slug: string;
  name: string;
  sku: string;
  car: string;
  category: string;
  brand: string;
  price: number;
  compareAt?: number;
  available: number;
  badge: string;
  image: string;
  color: string;
  description: string;
  specs: [string,string][];
};

const images = {
  brake: "photo-1486262715619-67b85e0b08d3",
  service: "photo-1487754180451-c456f719a1fc",
  car: "photo-1492144534655-ae79c964c9d7",
  engine: "photo-1619642751034-765dfdf7c58e",
};

export const storeProducts: StoreProduct[] = [
  {slug:"front-brake-pad-206",name:"لنت ترمز جلو پژو ۲۰۶",sku:"BR-P206-F-001",car:"پژو ۲۰۶ · ۲۰۷",category:"ترمز",brand:"تکستار",price:450000,compareAt:485000,available:18,badge:"پرفروش",image:images.brake,color:"#e8edf1",description:"لنت ترمز جلو با ترکیب اصطکاکی بادوام و عملکرد مطمئن در ترمزگیری روزمره.",specs:[["محور","جلو"],["جنس","ترکیب سرامیکی"],["تعداد در بسته","۴ عدد"],["سازگاری","پژو ۲۰۶، ۲۰۷"]]},
  {slug:"oil-filter-samand",name:"فیلتر روغن سرکان",sku:"FL-SK-1001",car:"پراید · تیبا · سمند",category:"روغن و فیلتر",brand:"سرکان",price:95000,available:46,badge:"اصل شرکتی",image:images.engine,color:"#e8edf1",description:"فیلتر روغن باکیفیت برای کمک به پاکیزگی روغن و محافظت از موتور خودرو.",specs:[["نوع","فیلتر روغن"],["برند","سرکان"],["سازگاری","پراید، تیبا، سمند"]]},
  {slug:"spark-plug-set",name:"شمع موتور (۴ عددی)",sku:"IG-SP-004",car:"پژو · سمند · دنا",category:"موتور",brand:"ایساکو",price:320000,available:27,badge:"موجود",image:images.service,color:"#e9e5dd",description:"ست چهار عددی شمع موتور برای جرقه‌زنی پایدار و احتراق مناسب.",specs:[["تعداد","۴ عدد"],["کاربری","موتور بنزینی"],["سازگاری","بر اساس کد موتور بررسی شود"]]},
  {slug:"engine-oil-10w40",name:"روغن موتور ۱۰W-40 چهار لیتری",sku:"OL-1040-4L",car:"خودروهای ایرانی",category:"روغن و فیلتر",brand:"بهران",price:870000,available:12,badge:"پیشنهاد سرویس",image:images.car,color:"#e8e9e7",description:"روغن موتور چهار لیتری؛ گرید و سطح کیفی را با دفترچه خودروی خود تطبیق دهید.",specs:[["گرید","۱۰W-40"],["حجم","۴ لیتر"],["برند","بهران"]]},
  {slug:"front-brake-disc-206",name:"دیسک ترمز جلو پژو ۲۰۶",sku:"BR-DI-206",car:"پژو ۲۰۶ · ۲۰۷",category:"ترمز",brand:"ایساکو",price:1100000,available:8,badge:"مناسب خودروی شما",image:images.brake,color:"#e8edf1",description:"دیسک ترمز جلو؛ پیش از خرید تیپ و سال تولید خودرو را بررسی کنید.",specs:[["محور","جلو"],["سازگاری","پژو ۲۰۶، ۲۰۷"]]},
  {slug:"air-filter-pride",name:"فیلتر هوای پراید",sku:"FL-AI-PR-01",car:"پراید ۱۳۱ · ۱۳۲",category:"روغن و فیلتر",brand:"سرکان",price:125000,available:31,badge:"موجود",image:images.engine,color:"#edf1f2",description:"فیلتر هوای جایگزین برای سرویس دوره‌ای خودروهای پراید.",specs:[["نوع","فیلتر هوا"],["سازگاری","پراید ۱۳۱، ۱۳۲"]]},
  {slug:"front-brake-pad-samand",name:"لنت ترمز جلو سمند",sku:"BR-SM-F-02",car:"سمند · سورن",category:"ترمز",brand:"آسیا لنت",price:520000,compareAt:590000,available:15,badge:"تخفیف",image:images.service,color:"#e9e5dd",description:"لنت ترمز جلو مناسب خانواده سمند؛ سازگاری دقیق را با تیپ خودرو تطبیق دهید.",specs:[["محور","جلو"],["سازگاری","سمند، سورن"]]},
  {slug:"battery-55ah",name:"باتری ۵۵ آمپر",sku:"EL-BT-55",car:"پراید · تیبا · ساینا",category:"برق و باتری",brand:"سپاهان",price:2350000,available:6,badge:"ارسال هماهنگ",image:images.car,color:"#edf0f4",description:"باتری ۵۵ آمپر با نصب و تحویل هماهنگ در شهرهای منتخب.",specs:[["ظرفیت","۵۵ آمپر ساعت"],["گارانتی","طبق کارت ضمانت سازنده"]]},
  {slug:"headlamp-dena",name:"چراغ جلو دنا پلاس راست",sku:"BD-DN-R-01",car:"دنا پلاس",category:"بدنه و روشنایی",brand:"مدرن",price:3240000,available:4,badge:"اصل شرکتی",image:images.car,color:"#e8e9e7",description:"چراغ جلو سمت راست دنا پلاس؛ قبل از سفارش سمت و تیپ خودرو را کنترل کنید.",specs:[["سمت","راست"],["سازگاری","دنا پلاس"]]},
  {slug:"service-kit-206-40k",name:"بسته سرویس ۴۰ هزار کیلومتر ۲۰۶",sku:"KIT-206-40K",car:"پژو ۲۰۶",category:"بسته سرویس",brand:"داروخانه خودرو",price:2100000,available:10,badge:"بسته اقتصادی",image:images.service,color:"#e9e5dd",description:"بسته پیشنهادی سرویس دوره‌ای شامل فیلترها، شمع و روغن موتور. موارد مصرف را با دفترچه خودرو تطبیق دهید.",specs:[["اقلام","فیلتر روغن، هوا، بنزین، شمع، روغن"],["سازگاری","پژو ۲۰۶؛ تیپ و موتور را بررسی کنید"]]},
  {slug:"service-kit-pride-40k",name:"بسته سرویس ۴۰ هزار کیلومتر پراید",sku:"KIT-PR-40K",car:"پراید ۱۳۱ · ۱۳۲",category:"بسته سرویس",brand:"داروخانه خودرو",price:1750000,available:8,badge:"سرویس دوره‌ای",image:images.engine,color:"#edf1f2",description:"پک نمونه سرویس دوره‌ای پراید شامل فیلتر روغن، فیلتر هوا، شمع و روغن؛ قبل از خرید کد موتور را بررسی کنید.",specs:[["اقلام","فیلتر روغن، فیلتر هوا، شمع، روغن"],["سازگاری","پراید ۱۳۱ و ۱۳۲"]]},
  {slug:"service-kit-samand-20k",name:"بسته سرویس ۲۰ هزار کیلومتر سمند",sku:"KIT-SM-20K",car:"سمند LX · سورن",category:"بسته سرویس",brand:"داروخانه خودرو",price:1890000,available:5,badge:"پیشنهاد سرویس",image:images.car,color:"#e8e9e7",description:"پک نمونه سرویس مصرفی سمند برای یادآوری اقلام مهم دوره‌ای؛ بازه را با دفترچه سازنده تطبیق دهید.",specs:[["اقلام","فیلتر روغن، هوا، روغن موتور"],["سازگاری","سمند و سورن؛ موتور را بررسی کنید"]]},
];

export const storeCategories = ["همه قطعات","ترمز","موتور","روغن و فیلتر","برق و باتری","بدنه و روشنایی","بسته سرویس"];

export function formatToman(value:number){return new Intl.NumberFormat("fa-IR").format(value)}
