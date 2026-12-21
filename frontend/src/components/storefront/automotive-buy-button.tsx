"use client";
import { useState } from "react";
import { BadgeCheck, ShoppingBag } from "lucide-react";
import { useCart } from "@/components/cart/cart-provider";
export function AutomotiveBuyButton({ sku, available }: {sku:string;available:number}) {
 const {addItem}=useCart();const [message,setMessage]=useState("");const [busy,setBusy]=useState(false);
 const add=async()=>{setBusy(true);setMessage("");try{await addItem(sku,1);setMessage("به سبد خرید اضافه شد.")}catch(error){setMessage(error instanceof Error?error.message:"افزودن به سبد انجام نشد.")}finally{setBusy(false)}};
 return <div className="automotive-buy"><button disabled={!available||busy} onClick={add}><ShoppingBag size={18}/>{busy?"در حال افزودن…":"افزودن به سبد خرید"}</button><small><BadgeCheck size={14}/>{available?"موجودی و سازگاری را هنگام ثبت سفارش بررسی کنید.":"در حال حاضر ناموجود"}</small>{message&&<p role="status">{message}</p>}</div>
}
