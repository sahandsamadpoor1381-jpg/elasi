import type { Product } from "@/types/catalog";


const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL || "/api/v1";


function getApiBaseUrl(): string {
  if (API_BASE_URL.startsWith("http")) return API_BASE_URL;
  if (typeof window === "undefined") {
    return `${process.env.API_SERVER_ORIGIN || "http://127.0.0.1:8000"}${API_BASE_URL}`;
  }
  return API_BASE_URL;
}


export async function getProducts(): Promise<Product[]> {
  const response = await fetch(
    `${getApiBaseUrl()}/products/`,
    {
      cache: "no-store",
    },
  );

  if (!response.ok) {
    throw new Error(
      `Failed to fetch products: ${response.status}`,
    );
  }

  return response.json();
}


export async function getProduct(
  slug: string,
): Promise<Product | null> {
  const response = await fetch(
    `${getApiBaseUrl()}/products/${encodeURIComponent(slug)}/`,
    {
      cache: "no-store",
    },
  );

  if (response.status === 404) {
    return null;
  }

  if (!response.ok) {
    throw new Error(
      `Failed to fetch product "${slug}": ${response.status}`,
    );
  }

  return response.json();
}