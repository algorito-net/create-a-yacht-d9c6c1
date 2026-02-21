"use client";

import { useState, useEffect } from "react";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { Anchor, Menu, X } from "lucide-react";
import { cn } from "@/lib/utils";

const NAV_LINKS = [
  { label: "Fleet", href: "/yachts" },
  { label: "Destinations", href: "/destinations" },
  { label: "About", href: "/about" },
  { label: "Contact", href: "/contact" },
];

export default function Navbar() {
  const [scrolled, setScrolled] = useState(false);
  const [mobileOpen, setMobileOpen] = useState(false);
  const pathname = usePathname();

  useEffect(() => {
    const handleScroll = () => setScrolled(window.scrollY > 20);
    window.addEventListener("scroll", handleScroll, { passive: true });
    return () => window.removeEventListener("scroll", handleScroll);
  }, []);

  useEffect(() => {
    setMobileOpen(false);
  }, [pathname]);

  useEffect(() => {
    if (mobileOpen) {
      document.body.style.overflow = "hidden";
    } else {
      document.body.style.overflow = "";
    }
    return () => {
      document.body.style.overflow = "";
    };
  }, [mobileOpen]);

  return (
    <>
      <header
        className={cn(
          "fixed top-0 left-0 right-0 z-50 transition-all duration-500 ease-in-out",
          scrolled
            ? "bg-card/95 backdrop-blur-md border-b border-border shadow-sm"
            : "bg-transparent border-b border-transparent"
        )}
      >
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between h-16 lg:h-20">
            {/* ── Logo ── */}
            <Link
              href="/"
              className="flex items-center gap-2.5 group shrink-0"
              aria-label="LuxeWave — Home"
            >
              <span
                className={cn(
                  "flex items-center justify-center w-9 h-9 rounded-xl transition-all duration-300",
                  "bg-primary group-hover:scale-110 group-hover:rotate-[-8deg]"
                )}
              >
                <Anchor className="w-5 h-5 text-primary-foreground" strokeWidth={2.2} />
              </span>
              <span
                className={cn(
                  "text-xl font-bold tracking-tight transition-colors duration-300",
                  scrolled ? "text-foreground" : "text-foreground"
                )}
                style={{ fontFamily: "'Space Grotesk', sans-serif" }}
              >
                Luxe<span className="text-primary">Wave</span>
              </span>
            </Link>

            {/* ── Desktop Nav ── */}
            <nav className="hidden md:flex items-center gap-1" aria-label="Main navigation">
              {NAV_LINKS.map((link) => {
                const isActive =
                  link.href === "/"
                    ? pathname === "/"
                    : pathname.startsWith(link.href);
                return (
                  <Link
                    key={link.href}
                    href={link.href}
                    className={cn(
                      "relative px-4 py-2 text-sm font-medium rounded-lg transition-colors duration-200",
                      "hover:text-primary hover:bg-muted/60",
                      isActive
                        ? "text-primary"
                        : scrolled
                        ? "text-foreground"
                        : "text-foreground/90"
                    )}
                    style={{ fontFamily: "'Space Grotesk', sans-serif" }}
                  >
                    {link.label}
                    {/* Active underline */}
                    <span
                      className={cn(
                        "absolute bottom-1 left-4 right-4 h-0.5 rounded-full bg-primary",
                        "transition-all duration-300 ease-out origin-left",
                        isActive ? "scale-x-100 opacity-100" : "scale-x-0 opacity-0"
                      )}
                    />
                  </Link>
                );
              })}
            </nav>

            {/* ── Desktop CTA Buttons ── */}
            <div className="hidden md:flex items-center gap-3">
              <Link
                href="/login"
                className={cn(
                  "px-4 py-2 text-sm font-medium rounded-lg transition-all duration-200",
                  "border border-border hover:border-primary/50 hover:text-primary hover:bg-muted/50",
                  "active:scale-95",
                  scrolled ? "text-foreground" : "text-foreground/90"
                )}
                style={{ fontFamily: "'Space Grotesk', sans-serif" }}
              >
                Login
              </Link>
              <Link
                href="/book"
                className={cn(
                  "px-5 py-2 text-sm font-semibold rounded-lg transition-all duration-200",
                  "bg-primary text-primary-foreground",
                  "hover:opacity-90 hover:shadow-lg hover:shadow-primary/25",
                  "active:scale-95"
                )}
                style={{ fontFamily: "'Space Grotesk', sans-serif" }}
              >
                Book Now
              </Link>
            </div>

            {/* ── Mobile Hamburger ── */}
            <button
              className={cn(
                "md:hidden flex items-center justify-center w-10 h-10 rounded-lg",
                "border border-border transition-all duration-200",
                "hover:bg-muted/60 active:scale-95",
                scrolled ? "text-foreground" : "text-foreground"
              )}
              onClick={() => setMobileOpen((prev) => !prev)}
              aria-label={mobileOpen ? "Close menu" : "Open menu"}
              aria-expanded={mobileOpen}
            >
              {mobileOpen ? (
                <X className="w-5 h-5" strokeWidth={2} />
              ) : (
                <Menu className="w-5 h-5" strokeWidth={2} />
              )}
            </button>
          </div>
        </div>

        {/* ── Mobile Drawer ── */}
        <div
          className={cn(
            "md:hidden overflow-hidden transition-all duration-500 ease-in-out",
            "bg-card/98 backdrop-blur-md border-b border-border",
            mobileOpen ? "max-h-[480px] opacity-100" : "max-h-0 opacity-0"
          )}
          aria-hidden={!mobileOpen}
        >
          <nav
            className="max-w-7xl mx-auto px-4 sm:px-6 pb-6 pt-2 flex flex-col gap-1"
            aria-label="Mobile navigation"
          >
            {NAV_LINKS.map((link, i) => {
              const isActive =
                link.href === "/"
                  ? pathname === "/"
                  : pathname.startsWith(link.href);
              return (
                <Link
                  key={link.href}
                  href={link.href}
                  className={cn(
                    "flex items-center gap-3 px-4 py-3.5 rounded-xl text-sm font-medium",
                    "transition-all duration-200 border",
                    isActive
                      ? "bg-primary/10 border-primary/30 text-primary"
                      : "border-transparent text-foreground/80 hover:bg-muted/60 hover:text-foreground hover:border-border"
                  )}
                  style={{
                    fontFamily: "'Space Grotesk', sans-serif",
                    transitionDelay: mobileOpen ? `${i * 50}ms` : "0ms",
                  }}
                >
                  {isActive && (
                    <span className="w-1.5 h-1.5 rounded-full bg-primary shrink-0" />
                  )}
                  {link.label}
                </Link>
              );
            })}

            {/* Mobile CTA */}
            <div className="flex flex-col gap-3 mt-4 pt-4 border-t border-border">
              <Link
                href="/login"
                className={cn(
                  "flex items-center justify-center px-4 py-3 rounded-xl text-sm font-medium",
                  "border border-border text-foreground hover:bg-muted/60 hover:border-primary/40",
                  "transition-all duration-200 active:scale-95"
                )}
                style={{ fontFamily: "'Space Grotesk', sans-serif" }}
              >
                Login
              </Link>
              <Link
                href="/book"
                className={cn(
                  "flex items-center justify-center px-4 py-3 rounded-xl text-sm font-semibold",
                  "bg-primary text-primary-foreground",
                  "hover:opacity-90 hover:shadow-lg hover:shadow-primary/25",
                  "transition-all duration-200 active:scale-95"
                )}
                style={{ fontFamily: "'Space Grotesk', sans-serif" }}
              >
                Book Now
              </Link>
            </div>
          </nav>
        </div>
      </header>

      {/* ── Mobile Overlay Backdrop ── */}
      {mobileOpen && (
        <div
          className="fixed inset-0 z-40 bg-background/40 backdrop-blur-sm md:hidden"
          onClick={() => setMobileOpen(false)}
          aria-hidden="true"
        />
      )}
    </>
  );
}