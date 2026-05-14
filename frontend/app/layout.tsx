import type { Metadata } from "next";

import { SiteNav } from "@/components/SiteNav";

import "./globals.css";

export const metadata: Metadata = {
  title: "RoomViz",
  description: "Visualize furniture in your room with AR and AI renders before you buy."
};

export default function RootLayout({
  children
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <head>
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link rel="preconnect" href="https://fonts.gstatic.com" crossOrigin="anonymous" />
        <link
          href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@300;400;600&family=DM+Sans:wght@300;400;500;700&family=Space+Mono:wght@400;700&display=swap"
          rel="stylesheet"
        />
      </head>
      <body>
        <div className="page-shell">
          <SiteNav />
          {children}
          <footer className="footer-strip">
            <div className="footer-logo">
              Room<span>Viz</span>
            </div>
            <div>India-first beta for trying furniture in AR before we switch on affiliate links.</div>
          </footer>
        </div>
      </body>
    </html>
  );
}
