import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "OPSMIND — Decision-to-Outcome Intelligence",
  description: "The intelligence layer connecting enterprise decisions to business outcomes.",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
