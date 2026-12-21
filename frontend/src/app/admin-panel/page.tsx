"use client";

import { useCallback, useEffect, useState } from "react";
import Link from "next/link";
import { Activity, AlertTriangle, ArrowLeft, Box, ClipboardList, ExternalLink, RefreshCw, ShoppingCart, Store, Users } from "lucide-react";
import { useAuth } from "@/components/auth/auth-provider";

const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL || "/api/v1";

type Dashboard = {
  metrics: { orders_today: number; awaiting_payment: number; low_stock_count: number; new_wholesale_applications: number; revenue_rial: number };
  orders: { id: string; customer: string; mobile: string; item_count: number; total_rial: number; status: string; status_label: string }[];
  low_stock: { sku: string; product: string; available: number }[];
  wholesale_applications: { id: number; name: string; mobile: string; city: string; status: string }[];
};
const toman = (rial: number) => new Intl.NumberFormat("fa-IR").format(Math.floor(rial / 10));
const faNumber = (value: number) => new Intl.NumberFormat("fa-IR").format(value);

export default function AdminPanelPage() {
  const { user, isLoading: authLoading } = useAuth();
  const [data, setData] = useState<Dashboard | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const reload = useCallback(async () => {
    setLoading(true);
    setError("");
    try {
      const response = await fetch(`${API_BASE_URL}/admin/dashboard/`, { credentials: "include", cache: "no-store" });
      if (response.status === 403) throw new Error("دسترسی این صفحه فقط برای کارکنان مجاز است.");
      if (!response.ok) throw new Error("دریافت اطلاعات داشبورد ممکن نشد.");
      setData(await response.json());
    } catch (requestError) {
      setError(requestError instanceof Error ? requestError.message : "ارتباط با سرور برقرار نشد.");
    } finally {
      setLoading(false);
    }
  }, []);
  useEffect(() => {
    if (authLoading || !user?.is_staff) return;
    const timer = window.setTimeout(() => { void reload(); }, 0);
    return () => window.clearTimeout(timer);
  }, [authLoading, user?.is_staff, reload]);

  if (authLoading) return <main className="admin-panel" dir="rtl"><div className="admin-loading"><RefreshCw size={19}/> در حال بررسی دسترسی…</div></main>;
  if (!user?.is_staff) return <main className="admin-panel" dir="rtl"><div className="admin-denied"><Store size={30}/><h1>پنل مدیریت</h1><p>{error || "برای مشاهده‌ی این بخش با حساب کاربری کارکنان وارد شوید."}</p><Link href="/login?next=/admin-panel">ورود کارکنان <ArrowLeft size={16}/></Link></div></main>;
  if (loading) return <main className="admin-panel" dir="rtl"><div className="admin-loading"><RefreshCw size={19}/> در حال بارگذاری پنل مدیریت…</div></main>;

  const metrics = data?.metrics;
  const cards = [
    { title: "سفارش امروز", value: metrics?.orders_today ?? 0, icon: ShoppingCart, tone: "blue" },
    { title: "در انتظار پرداخت", value: metrics?.awaiting_payment ?? 0, icon: ClipboardList, tone: "orange" },
    { title: "کالای کم‌موجود", value: metrics?.low_stock_count ?? 0, icon: AlertTriangle, tone: "red" },
    { title: "درخواست عمده‌ی جدید", value: metrics?.new_wholesale_applications ?? 0, icon: Users, tone: "green" },
  ];
  return <main className="admin-panel" dir="rtl"><div className="admin-wrap">
    <header className="admin-top"><div><span>داروخانه خودرو / مدیریت</span><h1>نمای کلی فروشگاه</h1><p>سلام {user.first_name || "مدیر"}؛ وضعیت امروز فروشگاه را اینجا ببین.</p></div><button onClick={() => void reload()}><RefreshCw size={16}/> به‌روزرسانی</button></header>
    {error && <div className="admin-error" role="alert">{error}</div>}
    <div className="admin-metrics">{cards.map(({ title, value, icon: Icon, tone }) => <article className="admin-metric" key={title}><span className={`metric-icon ${tone}`}><Icon size={18}/></span><div><small>{title}</small><strong>{faNumber(value)}</strong></div></article>)}</div>
    <section className="admin-revenue"><span><Activity size={18}/> فروش ثبت‌شده</span><strong>{toman(metrics?.revenue_rial ?? 0)} <small>تومان</small></strong><small>بر اساس سفارش‌های پرداخت‌شده</small></section>
    <div className="admin-content-grid">
      <section className="admin-table-card"><header><div><h2>آخرین سفارش‌ها</h2><small>۸ سفارش اخیر</small></div><a href="/admin/orders/order/">مدیریت سفارش‌ها <ExternalLink size={14}/></a></header>{data?.orders.length ? <div className="admin-order-list">{data.orders.map(order => <article key={order.id}><span className="order-mark"><ShoppingCart size={15}/></span><div className="admin-order-main"><strong>#{order.id.slice(0, 8)}</strong><small>{order.customer} · {order.mobile}</small></div><span className={`order-status status-${order.status}`}>{order.status_label}</span><span className="admin-order-total">{toman(order.total_rial)} <small>تومان</small></span></article>)}</div> : <div className="admin-empty">{error || "هنوز سفارشی ثبت نشده است."}</div>}</section>
      <section className="admin-table-card"><header><div><h2>موجودی رو به اتمام</h2><small>آستانه هشدار: ۵ عدد</small></div><a href="/admin/inventory/inventorybalance/">موجودی <ExternalLink size={14}/></a></header>{data?.low_stock.length ? <div className="admin-stock-list">{data.low_stock.map(item => <article key={item.sku}><span className="stock-warning"><Box size={16}/></span><div><strong>{item.product}</strong><small>{item.sku}</small></div><b>{faNumber(item.available)} عدد</b></article>)}</div> : <div className="admin-empty">{error || "مورد کم‌موجودی وجود ندارد."}</div>}</section>
      <section className="admin-table-card wholesale-table"><header><div><h2>درخواست‌های خرید عمده</h2><small>درخواست‌های اخیر</small></div><a href="/admin/wholesale/wholesaleapplication/">مشاهده همه <ExternalLink size={14}/></a></header>{data?.wholesale_applications.length ? <div className="admin-stock-list">{data.wholesale_applications.map(application => <article key={application.id}><span className="stock-warning wholesale"><Store size={16}/></span><div><strong>{application.name} · {application.city}</strong><small>{application.mobile}</small></div><b>{application.status === "new" ? "جدید" : application.status}</b></article>)}</div> : <div className="admin-empty">{error || "درخواستی ثبت نشده است."}</div>}</section>
    </div>
    <footer className="admin-footer"><span>برای ویرایش و پیگیری جزئیات، از مدیریت امن کارکنان استفاده کنید.</span><a href="/admin/">ورود به مدیریت Django <ArrowLeft size={15}/></a></footer>
  </div></main>;
}
