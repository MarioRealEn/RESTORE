import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "RESTORE · IEEE 24-bus Explorer",
  description: "Interactive research dashboard for the IEEE 24-bus RTS dataset.",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
