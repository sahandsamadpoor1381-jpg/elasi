"use client";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { Search, ShoppingBag, Wrench } from "lucide-react";
import { StoreNavigation } from "./store-navigation";
import { GarageManager } from "./garage-manager";

export function AppChrome({ children }: { children: React.ReactNode }) {
  const pathname = usePathname();
  if (pathname === "/") return children;
  return <>
    <div className="ticker"><span className="ticker-dot"/> اصالت قطعه، سلامت خودرو <b>·</b> ارسال به سراسر ایران <b>·</b> فروش خرده و عمده</div>
    <header className="garage-header"><Link className="brand" href="/" aria-label="داروخانه خودرو"><span className="brand-mark"><Wrench size={22}/></span><span>داروخانه <span className="brand-orange">خودرو</span><small>نسخه‌ی سلامت خودروی شما</small></span></Link><StoreNavigation/><div className="header-tools"><GarageManager/><Link href="/products" aria-label="جستجو"><Search size={19}/></Link><Link className="account-btn" href="/login">ورود / عضویت</Link><Link className="bag-btn" href="/cart"><ShoppingBag size={19}/><span>سبد خرید</span></Link></div></header>
    {children}
    <footer className="garage-footer"><Link className="brand footer-brand" href="/"><span className="brand-mark"><Wrench size={20}/></span><span>داروخانه <span className="brand-orange">خودرو</span><small>نسخه‌ی سلامت خودروی شما</small></span></Link><p>قطعه‌ی درست، برای مسیرهای مطمئن.</p><div className="footer-links"><Link href="/products">کاتالوگ قطعات</Link><Link href="/service-kits">بسته‌های سرویس</Link><Link href="/wholesale">خرید عمده</Link><Link href="/login">ورود و عضویت</Link></div><span>© داروخانه خودرو · همراه هر مسیر</span></footer>
  </>;
}
