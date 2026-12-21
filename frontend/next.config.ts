import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  // Arena preview hostnames are generated per workspace; allow the preview domain in dev.
  allowedDevOrigins: ["*.e2b.app"],
  skipTrailingSlashRedirect: true,
  async headers() {
    return [{ source: "/", headers: [{ key: "Cache-Control", value: "no-store, max-age=0, must-revalidate" }] }];
  },
  async rewrites() {
    const apiOrigin = process.env.API_SERVER_ORIGIN || "http://127.0.0.1:8000";
    return [
      { source: "/api/v1/:path*/", destination: `${apiOrigin}/api/v1/:path*/` },
      { source: "/api/v1/:path*", destination: `${apiOrigin}/api/v1/:path*/` },
      { source: "/admin/:path*/", destination: `${apiOrigin}/admin/:path*/` },
      { source: "/admin/:path*", destination: `${apiOrigin}/admin/:path*/` },
      { source: "/static/:path*", destination: `${apiOrigin}/static/:path*` },
    ];
  },
  images: {
    dangerouslyAllowLocalIP: true,

    remotePatterns: [
      {
        protocol: "http",
        hostname: "127.0.0.1",
        port: "8000",
        pathname: "/media/**",
      },
    ],
  },
};

export default nextConfig;