import type { Metadata } from "next";
import localFont from "next/font/local";
import { AuthProvider } from "@/components/auth/auth-provider";
import { AppChrome } from "@/components/site-header/app-chrome";
import { CartProvider } from "@/components/cart/cart-provider";
import "./nocturne.css";

const peyda = localFont({src:[{path:"../assets/fonts/peyda/Peyda-Regular.ttf",weight:"400"},{path:"../assets/fonts/peyda/Peyda-Medium.ttf",weight:"500"},{path:"../assets/fonts/peyda/Peyda-SemiBold.ttf",weight:"600"},{path:"../assets/fonts/peyda/Peyda-Bold.ttf",weight:"700"}],variable:"--font-peyda",display:"swap"});
export const metadata: Metadata = { title:{default:"داروخانه خودرو | فروشگاه تخصصی قطعات خودروهای ایرانی",template:"%s | داروخانه خودرو"}, description:"داروخانه خودرو؛ مرجع تخصصی خرید خرده و عمده قطعات یدکی خودروهای ایرانی با ضمانت اصالت و مشاوره تخصصی." };
export default function RootLayout({children}:{children:React.ReactNode}) { return <html lang="fa" dir="rtl" className={peyda.variable}><body><AuthProvider><CartProvider><AppChrome>{children}</AppChrome></CartProvider></AuthProvider></body></html>; }
