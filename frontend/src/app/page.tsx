"use client";

import { useEffect, useMemo, useState } from "react";
import Link from "next/link";
import { ArrowDownLeft, ArrowLeft, ArrowUpLeft, BadgeCheck, CarFront, ChevronDown, Search, ShoppingBag, Wrench } from "lucide-react";
import { GarageManager } from "@/components/site-header/garage-manager";
import { storeProducts, formatToman } from "@/data/store-products";

const heroSlides = [
  { image: "photo-1486262715619-67b85e0b08d3", kicker: "DRIVE WITH CONFIDENCE", title: "پیدا کردن قطعه‌ی درست، از اینجا شروع می‌شود.", detail: "قطعاتی که با خودروی شما جورند؛ انتخابی مطمئن برای هر مسیر." },
  { image: "photo-1487754180451-c456f719a1fc", kicker: "BUILT FOR THE ROAD", title: "کیفیتِ مسیر، به انتخابِ قطعه بستگی دارد.", detail: "قطعات منتخب خودروهای ایرانی، با مشخصات روشن و خرید آسان." },
  { image: "photo-1492144534655-ae79c964c9d7", kicker: "THE RIGHT FIT", title: "برای هر خودرو، انتخابی حساب‌شده.", detail: "خودرویت را مشخص کن و قطعات مرتبط را راحت‌تر پیدا کن." },
];
const categoryItems = ["ترمز", "موتور", "روغن و فیلتر", "برق و باتری", "بدنه و روشنایی", "بسته سرویس"];
const makes = ["پژو", "ایران‌خودرو", "سایپا", "پارس‌خودرو"];
const models: Record<string, string[]> = { "پژو": ["۲۰۶", "۲۰۷", "پارس", "۴۰۵"], "ایران‌خودرو": ["سمند LX", "دنا پلاس", "تارا", "رانا پلاس"], "سایپا": ["پراید ۱۳۱", "تیبا ۲", "ساینا S", "شاهین"], "پارس‌خودرو": ["کوئیک", "اطلس", "پارس تندر"] };
const imageUrl = (id: string, width = 700) => `https://images.unsplash.com/${id}?auto=format&fit=crop&w=${width}&q=85`;

export default function Home() {
  const [slide, setSlide] = useState(0);
  const [query, setQuery] = useState("");
  const [make, setMake] = useState(makes[0]);
  const [model, setModel] = useState("۲۰۶");
  const [trim, setTrim] = useState("تیپ ۲");
  const [year, setYear] = useState("۱۴۰۰");
  const [saved, setSaved] = useState(false);
  const [introState, setIntroState] = useState<"loading" | "leaving" | "done">("loading");
  const [loadProgress, setLoadProgress] = useState(0);
  useEffect(() => {
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    let value = 0;
    let finishTimer = 0;
    let hideTimer = 0;
    const timer = window.setInterval(() => {
      value = Math.min(100, value + 4);
      setLoadProgress(value);
      if (value === 100) {
        window.clearInterval(timer);
        finishTimer = window.setTimeout(() => setIntroState("leaving"), 480);
        hideTimer = window.setTimeout(() => setIntroState("done"), 1450);
      }
    }, 60);
    return () => { window.clearInterval(timer); window.clearTimeout(finishTimer); window.clearTimeout(hideTimer); };
  }, []);
  useEffect(() => {
    const targets = document.querySelectorAll<HTMLElement>(".nocturne-frame, .nocturne-signature, .nocturne-reveal");
    targets.forEach(el => el.classList.add("nocturne-reveal"));
    if (!("IntersectionObserver" in window)) { targets.forEach(el => el.classList.add("is-in")); return; }
    const observer = new IntersectionObserver(entries => entries.forEach(entry => {
      if (entry.isIntersecting) { entry.target.classList.add("is-in"); observer.unobserve(entry.target); }
    }), { threshold: 0.12, rootMargin: "0px 0px -28px 0px" });
    targets.forEach(el => observer.observe(el));
    return () => observer.disconnect();
  }, []);
  useEffect(() => {
    let frame = 0;
    const update = () => {
      cancelAnimationFrame(frame);
      frame = requestAnimationFrame(() => {
        const max = document.documentElement.scrollHeight - window.innerHeight;
        document.documentElement.style.setProperty("--scroll-progress", `${max > 0 ? (window.scrollY / max) * 100 : 0}%`);
        document.documentElement.style.setProperty("--backdrop-shift", `${Math.min(window.scrollY * 0.035, 68)}px`);
        document.querySelectorAll<HTMLElement>(".nocturne-reveal").forEach(target => {
          const box = target.getBoundingClientRect();
          const distance = box.height + window.innerHeight * 0.9;
          const progress = distance > 0 ? Math.max(0, Math.min(1, (window.innerHeight * 0.9 - box.top) / distance)) : 1;
          target.style.setProperty("--view-progress", progress.toFixed(3));
        });
      });
    };
    update();
    window.addEventListener("scroll", update, { passive: true });
    window.addEventListener("resize", update);
    return () => { cancelAnimationFrame(frame); window.removeEventListener("scroll", update); window.removeEventListener("resize", update); };
  }, []);
  const visibleProducts = useMemo(() => storeProducts.filter(product => `${product.name} ${product.car} ${product.category}`.includes(query.trim())), [query]);
  const trackTilt = (event: React.PointerEvent<HTMLElement>) => {
    if (event.pointerType === "touch") return;
    const rect = event.currentTarget.getBoundingClientRect();
    const x = (event.clientX - rect.left) / rect.width - 0.5;
    const y = (event.clientY - rect.top) / rect.height - 0.5;
    event.currentTarget.style.setProperty("--tilt-x", `${-y * 7}deg`);
    event.currentTarget.style.setProperty("--tilt-y", `${x * 9}deg`);
    event.currentTarget.style.setProperty("--pointer-x", `${(x + 0.5) * 100}%`);
    event.currentTarget.style.setProperty("--pointer-y", `${(y + 0.5) * 100}%`);
  };
  const resetTilt = (event: React.PointerEvent<HTMLElement>) => {
    event.currentTarget.style.setProperty("--tilt-x", "0deg");
    event.currentTarget.style.setProperty("--tilt-y", "0deg");
  };
  const saveVehicle = () => {
    const label = `${make} ${model} ${trim} — ${year}`;
    try {
      localStorage.setItem("auto-pharmacy-garage", label);
      const key = "auto-pharmacy-garage-list";
      const list = JSON.parse(localStorage.getItem(key) || "[]") as { id: string; brand: string; model: string; trim: string; year: string; label: string }[];
      if (!list.some(vehicle => vehicle.label === label)) list.push({ id: crypto.randomUUID(), brand: make, model, trim, year, label });
      localStorage.setItem(key, JSON.stringify(list));
      window.dispatchEvent(new Event("garage-change"));
      setSaved(true);
    } catch { setSaved(false); }
  };

  return <main className="nocturne-page" dir="rtl">
    {introState !== "done" && <div className={`motion-intro${introState === "leaving" ? " is-leaving" : ""}`} role="status" aria-label={`در حال آماده‌سازی فروشگاه، ${loadProgress} درصد`}>
      <div className="motion-backdrop" style={{ backgroundImage: `url(${imageUrl(heroSlides[0].image, 1800)})` }}/>
      <div className="motion-panel"><span className="motion-side motion-loading">Loading</span><div className="motion-wordmark"><strong>DRIVE</strong><strong>READY</strong><small>داروخانه خودرو · PARTS FOR THE ROAD</small></div><span className="motion-side motion-percent">{loadProgress}%</span><div className="motion-meter"><i style={{ width: `${loadProgress}%` }}/></div></div>
    </div>}
    <div className="nocturne-backdrop" style={{ backgroundImage: `url(${imageUrl(heroSlides[slide].image, 1800)})` }} aria-hidden="true" />
    <header className="nocturne-nav">
      <Link href="/" className="nocturne-brand"><span className="nocturne-brand-mark"><Wrench size={19}/></span><span>داروخانه <b>خودرو</b><small>قطعه‌ی درست، مسیرِ مطمئن</small></span></Link>
      <nav aria-label="ناوبری اصلی"><a href="#catalog">محصولات</a><a href="#fitment">انتخاب خودرو</a><Link href="/wholesale">خرید همکاری</Link></nav>
      <div className="nocturne-tools"><GarageManager/><Link href="/login">ورود</Link><Link className="nocturne-cart" href="/cart"><ShoppingBag size={17}/><span>سبد خرید</span></Link></div>
    </header>

    <section className="nocturne-stage" aria-label="پیشنهادهای داروخانه خودرو">
      <div className="nocturne-frame" onPointerMove={trackTilt} onPointerLeave={resetTilt}>
        <div className="nocturne-frame-inner">
          <div className="nocturne-topline"><span>داروخانه خودرو <i> / </i> انتخاب‌های این هفته</span><div className="manual-slider"><button onClick={() => setSlide((slide + heroSlides.length - 1) % heroSlides.length)} aria-label="اسلاید قبلی">‹</button><span>{String(slide + 1).padStart(2, "0")} <i>/</i> 0{heroSlides.length}</span><button onClick={() => setSlide((slide + 1) % heroSlides.length)} aria-label="اسلاید بعدی">›</button></div></div>
          <div className="nocturne-intro"><div><span className="nocturne-kicker"><i/> {heroSlides[slide].kicker}</span><h1>{heroSlides[slide].title}</h1></div><p>{heroSlides[slide].detail}</p></div>
          <div className="nocturne-card-grid" id="catalog">
            {storeProducts.slice(0, 4).map((product, index) => <Link className="nocturne-product" href={`/products/${product.slug}`} key={product.sku} style={{ "--card-index": index } as React.CSSProperties} onPointerMove={trackTilt} onPointerLeave={resetTilt}>
              <div className="nocturne-product-image" style={{ backgroundImage: `url(${imageUrl(product.image)})` }}><span>{product.badge}</span><b><ArrowUpLeft size={18}/></b></div>
              <div className="nocturne-product-copy"><small>{product.category} <i>·</i> {product.brand}</small><strong>{product.name}</strong><span className="nocturne-price">{formatToman(product.price)} <small>تومان</small></span></div>
            </Link>)}
          </div>
          <div className="nocturne-frame-bottom"><div className="nocturne-assurance"><BadgeCheck size={17}/> ضمانت اصالت <i/> ارسال به سراسر ایران</div><a href="#fitment">کشف قطعات مناسب <span><ArrowDownLeft size={16}/></span></a></div>
        </div>
      </div>
      <div className="nocturne-signature"><span>PARTS FOR THE ROAD AHEAD</span><span>SELECTED WITH CARE · ۱۴۰۵</span></div>
    </section>

    <section className="nocturne-fitment nocturne-reveal" id="fitment">
      <div className="nocturne-fitment-heading"><span className="nocturne-section-index">۰۱ <i> / ۰۳</i></span><div><small>اول خودروی تو</small><h2>قطعه‌ی مناسب ماشینت را پیدا کن.</h2></div><p>خودرو را انتخاب کن تا شروع خرید دقیق‌تر باشد.</p></div>
      <div className="nocturne-fitment-controls"><div className="nocturne-select"><select aria-label="برند خودرو" value={make} onChange={event => { setMake(event.target.value); setModel(models[event.target.value][0]); }} >{makes.map(item => <option key={item}>{item}</option>)}</select><ChevronDown size={16}/></div><div className="nocturne-select"><select aria-label="مدل خودرو" value={model} onChange={event => setModel(event.target.value)}>{(models[make] || []).map(item => <option key={item}>{item}</option>)}</select><ChevronDown size={16}/></div><div className="nocturne-select"><select aria-label="تیپ خودرو" value={trim} onChange={event => setTrim(event.target.value)}>{["تیپ ۱", "تیپ ۲", "تیپ ۵", "LX", "TU5"].map(item => <option key={item}>{item}</option>)}</select><ChevronDown size={16}/></div><div className="nocturne-select"><select aria-label="سال تولید" value={year} onChange={event => setYear(event.target.value)}>{Array.from({ length: 25 }, (_, index) => new Intl.NumberFormat("fa-IR").format(1404 - index)).map(item => <option key={item}>{item}</option>)}</select><ChevronDown size={16}/></div><button className="nocturne-submit" onClick={saveVehicle}><CarFront size={18}/>{saved ? "خودرو ذخیره شد" : "ذخیره‌ی خودروی من"}<ArrowLeft size={16}/></button></div>
    </section>

    <section className="nocturne-collections nocturne-reveal"><div className="nocturne-section-head"><div><span className="nocturne-section-index">۰۲ <i> / ۰۳</i></span><small>از کجا شروع کنیم؟</small><h2>قطعات، مرتب و آماده‌ی انتخاب.</h2></div><p>از سرویس روزانه تا قطعات ضروری؛ مسیر خریدت را کوتاه کن.</p></div><div className="nocturne-category-list">{categoryItems.map((category, index) => <Link href={`/products?category=${encodeURIComponent(category)}`} className="nocturne-category" key={category}><span>۰{index + 1}</span><strong>{category}</strong><ArrowUpLeft size={18}/></Link>)}</div></section>

    <section className="nocturne-products nocturne-reveal"><div className="nocturne-section-head"><div><span className="nocturne-section-index">۰۳ <i> / ۰۳</i></span><small>انتخاب‌های مطمئن</small><h2>قطعه‌ی بعدیِ مسیرت.</h2></div><label className="nocturne-search"><Search size={17}/><input value={query} onChange={event => setQuery(event.target.value)} placeholder="جست‌وجوی قطعه، خودرو یا دسته"/></label></div><div className="nocturne-product-list">{visibleProducts.slice(0, 6).map(product => <Link href={`/products/${product.slug}`} className="nocturne-row-product" key={product.sku}><span className="nocturne-row-image" style={{ backgroundImage: `url(${imageUrl(product.image, 300)})` }}/><span className="nocturne-row-title"><small>{product.category} · {product.sku}</small><strong>{product.name}</strong><em>{product.car}</em></span><b>{formatToman(product.price)} <small>تومان</small></b><ArrowUpLeft size={18}/></Link>)}</div>{visibleProducts.length === 0 && <p className="nocturne-empty">محصولی پیدا نشد؛ عبارت دیگری را جست‌وجو کن.</p>}<Link className="nocturne-all" href="/products">دیدن همه‌ی قطعات <ArrowLeft size={16}/></Link></section>

    <footer className="nocturne-footer"><Link href="/" className="nocturne-brand"><span className="nocturne-brand-mark"><Wrench size={19}/></span><span>داروخانه <b>خودرو</b><small>قطعه‌ی درست، مسیرِ مطمئن</small></span></Link><p>با خیالِ راحت، ادامه بده.</p><span>© داروخانه خودرو · ۱۴۰۵</span></footer>
  </main>;
}
