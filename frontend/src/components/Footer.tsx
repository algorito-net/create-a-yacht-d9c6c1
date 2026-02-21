"use client";

import Link from "next/link";
import { useState } from "react";
import {
  Anchor,
  Instagram,
  Twitter,
  Facebook,
  Youtube,
  Linkedin,
  MapPin,
  Phone,
  Mail,
  Clock,
  Send,
  ChevronRight,
  ArrowRight,
} from "lucide-react";

const socialLinks = [
  { icon: Instagram, href: "https://instagram.com", label: "Instagram" },
  { icon: Twitter, href: "https://twitter.com", label: "Twitter / X" },
  { icon: Facebook, href: "https://facebook.com", label: "Facebook" },
  { icon: Youtube, href: "https://youtube.com", label: "YouTube" },
  { icon: Linkedin, href: "https://linkedin.com", label: "LinkedIn" },
];

const quickLinks = [
  { label: "Our Fleet", href: "/yachts" },
  { label: "About Us", href: "/about" },
  { label: "Destinations", href: "/destinations" },
  { label: "Charter Packages", href: "/packages" },
  { label: "Crew & Services", href: "/services" },
  { label: "Blog & News", href: "/blog" },
  { label: "FAQ", href: "/faq" },
  { label: "Contact Us", href: "/contact" },
];

const fleetTypes = [
  { label: "Motor Yachts", href: "/yachts?type=motor" },
  { label: "Sailing Yachts", href: "/yachts?type=sailing" },
  { label: "Catamarans", href: "/yachts?type=catamaran" },
  { label: "Superyachts", href: "/yachts?type=super" },
  { label: "Explorer Yachts", href: "/yachts?type=explorer" },
  { label: "Classic Yachts", href: "/yachts?type=classic" },
  { label: "Sport Cruisers", href: "/yachts?type=sport" },
  { label: "Gulets", href: "/yachts?type=gulet" },
];

const contactInfo = [
  {
    icon: MapPin,
    label: "Headquarters",
    value: "Marina Grande, 80073\nCapri, Italy",
  },
  {
    icon: Phone,
    label: "Charter Desk",
    value: "+39 081 837 0000",
  },
  {
    icon: Mail,
    label: "Email Us",
    value: "charter@azureyachts.com",
  },
  {
    icon: Clock,
    label: "Office Hours",
    value: "Mon–Sat: 8:00 AM – 8:00 PM CET",
  },
];

export default function Footer() {
  const [email, setEmail] = useState("");
  const [subscribed, setSubscribed] = useState(false);
  const [loading, setLoading] = useState(false);

  const handleSubscribe = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!email.trim()) return;
    setLoading(true);
    await new Promise((r) => setTimeout(r, 900));
    setSubscribed(true);
    setLoading(false);
    setEmail("");
  };

  return (
    <footer
      className="relative bg-foreground text-background overflow-hidden"
      style={{ fontFamily: "'Space Grotesk', sans-serif" }}
    >
      {/* ── Anchor Wave SVG Decoration ─────────────────────────────────── */}
      <div className="absolute top-0 left-0 w-full overflow-hidden leading-[0] pointer-events-none">
        <svg
          viewBox="0 0 1440 80"
          xmlns="http://www.w3.org/2000/svg"
          preserveAspectRatio="none"
          className="w-full h-20 block"
          aria-hidden="true"
        >
          <path
            d="M0,40 C180,80 360,0 540,40 C720,80 900,0 1080,40 C1260,80 1380,20 1440,40 L1440,0 L0,0 Z"
            fill="hsl(var(--background))"
          />
          {/* Floating anchor icons along wave */}
          <g fill="hsl(var(--primary))" opacity="0.18">
            <text x="120" y="28" fontSize="14" textAnchor="middle">
              ⚓
            </text>
            <text x="420" y="52" fontSize="11" textAnchor="middle">
              ⚓
            </text>
            <text x="760" y="32" fontSize="16" textAnchor="middle">
              ⚓
            </text>
            <text x="1060" y="50" fontSize="10" textAnchor="middle">
              ⚓
            </text>
            <text x="1320" y="30" fontSize="13" textAnchor="middle">
              ⚓
            </text>
          </g>
        </svg>
      </div>

      {/* ── Subtle Background Pattern ───────────────────────────────────── */}
      <div
        className="absolute inset-0 opacity-[0.03] pointer-events-none"
        style={{
          backgroundImage: `url("data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='none' fill-rule='evenodd'%3E%3Cg fill='%23ffffff' fill-opacity='1'%3E%3Cpath d='M36 34v-4h-2v4h-4v2h4v4h2v-4h4v-2h-4zm0-30V0h-2v4h-4v2h4v4h2V6h4V4h-4zM6 34v-4H4v4H0v2h4v4h2v-4h4v-2H6zM6 4V0H4v4H0v2h4v4h2V6h4V4H6z'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E")`,
        }}
        aria-hidden="true"
      />

      <div className="relative z-10 max-w-7xl mx-auto px-6 pt-24 pb-0">
        {/* ── Newsletter Banner ───────────────────────────────────────────── */}
        <div className="mb-16 rounded-2xl border border-background/10 bg-background/5 backdrop-blur-sm p-8 flex flex-col md:flex-row items-center gap-6 justify-between">
          <div className="flex-1 min-w-0">
            <h3 className="text-xl font-bold text-background mb-1 tracking-tight">
              Set Sail With Exclusive Offers
            </h3>
            <p className="text-background/60 text-sm leading-relaxed">
              Join 12,000+ seafarers receiving curated itineraries, early-access
              deals, and luxury charter insights.
            </p>
          </div>
          <form
            onSubmit={handleSubscribe}
            className="flex flex-col sm:flex-row gap-3 w-full md:w-auto md:min-w-[380px]"
          >
            {subscribed ? (
              <div className="flex items-center gap-2 px-5 py-3 rounded-lg bg-primary/20 border border-primary/30 text-background text-sm font-medium w-full justify-center">
                <span className="text-lg">🎉</span>
                You&apos;re on board! Welcome aboard.
              </div>
            ) : (
              <>
                <input
                  type="email"
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  placeholder="your@email.com"
                  required
                  className="flex-1 rounded-lg border border-background/20 bg-background/10 px-4 py-3 text-sm text-background placeholder:text-background/40 focus:outline-none focus:border-primary focus:bg-background/15 transition-all"
                />
                <button
                  type="submit"
                  disabled={loading}
                  className="flex items-center justify-center gap-2 rounded-lg bg-primary px-5 py-3 text-sm font-semibold text-primary-foreground transition-all hover:opacity-90 active:scale-95 disabled:opacity-60 whitespace-nowrap"
                >
                  {loading ? (
                    <span className="inline-block h-4 w-4 animate-spin rounded-full border-2 border-current border-t-transparent" />
                  ) : (
                    <Send className="h-4 w-4" />
                  )}
                  {loading ? "Subscribing…" : "Subscribe"}
                </button>
              </>
            )}
          </form>
        </div>

        {/* ── Main Four-Column Grid ───────────────────────────────────────── */}
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-10 pb-16 border-b border-background/10">
          {/* ── Column 1: Brand ──────────────────────────────────────────── */}
          <div className="flex flex-col gap-5">
            {/* Logo */}
            <Link href="/" className="group flex items-center gap-3 w-fit">
              <div className="flex h-11 w-11 items-center justify-center rounded-xl bg-primary shadow-lg group-hover:scale-105 transition-transform duration-200">
                <Anchor className="h-5 w-5 text-primary-foreground" />
              </div>
              <span className="text-xl font-extrabold text-background tracking-tight leading-none">
                Azure
                <br />
                <span className="text-primary text-sm font-semibold tracking-[0.15em] uppercase">
                  Yachts
                </span>
              </span>
            </Link>

            {/* Tagline */}
            <p className="text-background/60 text-sm leading-relaxed max-w-xs">
              Setting the standard in luxury yacht charters since 2002.
              Unforgettable voyages across the world's most coveted waters.
            </p>

            {/* Rating Badge */}
            <div className="flex items-center gap-2">
              <div className="flex gap-0.5">
                {Array.from({ length: 5 }).map((_, i) => (
                  <span key={i} className="text-primary text-sm">
                    ★
                  </span>
                ))}
              </div>
              <span className="text-background/50 text-xs">
                4.9 · 2,400+ reviews
              </span>
            </div>

            {/* Social Icons */}
            <div className="flex items-center gap-3 flex-wrap">
              {socialLinks.map(({ icon: Icon, href, label }) => (
                <a
                  key={label}
                  href={href}
                  target="_blank"
                  rel="noopener noreferrer"
                  aria-label={label}
                  className="group flex h-9 w-9 items-center justify-center rounded-full border border-background/15 bg-background/5 text-background/60 hover:border-primary hover:bg-primary hover:text-primary-foreground transition-all duration-200 active:scale-90"
                >
                  <Icon className="h-4 w-4" />
                </a>
              ))}
            </div>

            {/* Certifications row */}
            <div className="flex flex-wrap gap-2 mt-1">
              {["MCA", "MYBA", "ISO 9001", "RINA"].map((cert) => (
                <span
                  key={cert}
                  className="rounded-full border border-background/15 px-2.5 py-0.5 text-[10px] font-semibold text-background/50 tracking-wider uppercase"
                >
                  {cert}
                </span>
              ))}
            </div>
          </div>

          {/* ── Column 2: Quick Links ─────────────────────────────────────── */}
          <div>
            <h4 className="text-background font-bold text-sm uppercase tracking-widest mb-5 flex items-center gap-2">
              <span className="h-px w-4 bg-primary inline-block" />
              Quick Links
            </h4>
            <ul className="space-y-2.5">
              {quickLinks.map(({ label, href }) => (
                <li key={label}>
                  <Link
                    href={href}
                    className="group flex items-center gap-2 text-sm text-background/60 hover:text-background transition-colors duration-150"
                  >
                    <ChevronRight className="h-3.5 w-3.5 text-primary opacity-0 group-hover:opacity-100 -translate-x-1 group-hover:translate-x-0 transition-all duration-150" />
                    <span className="group-hover:translate-x-1 transition-transform duration-150">
                      {label}
                    </span>
                  </Link>
                </li>
              ))}
            </ul>
          </div>

          {/* ── Column 3: Fleet Types ─────────────────────────────────────── */}
          <div>
            <h4 className="text-background font-bold text-sm uppercase tracking-widest mb-5 flex items-center gap-2">
              <span className="h-px w-4 bg-primary inline-block" />
              Our Fleet
            </h4>
            <ul className="space-y-2.5">
              {fleetTypes.map(({ label, href }) => (
                <li key={label}>
                  <Link
                    href={href}
                    className="group flex items-center gap-2 text-sm text-background/60 hover:text-background transition-colors duration-150"
                  >
                    <ChevronRight className="h-3.5 w-3.5 text-primary opacity-0 group-hover:opacity-100 -translate-x-1 group-hover:translate-x-0 transition-all duration-150" />
                    <span className="group-hover:translate-x-1 transition-transform duration-150">
                      {label}
                    </span>
                  </Link>
                </li>
              ))}
            </ul>

            {/* Mini CTA */}
            <Link
              href="/yachts"
              className="group mt-6 inline-flex items-center gap-1.5 rounded-lg border border-primary/40 bg-primary/10 px-3.5 py-2 text-xs font-semibold text-primary hover:bg-primary hover:text-primary-foreground transition-all duration-200"
            >
              Browse Full Fleet
              <ArrowRight className="h-3.5 w-3.5 group-hover:translate-x-0.5 transition-transform" />
            </Link>
          </div>

          {/* ── Column 4: Contact Info ────────────────────────────────────── */}
          <div>
            <h4 className="text-background font-bold text-sm uppercase tracking-widest mb-5 flex items-center gap-2">
              <span className="h-px w-4 bg-primary inline-block" />
              Contact Us
            </h4>
            <ul className="space-y-5">
              {contactInfo.map(({ icon: Icon, label, value }) => (
                <li key={label} className="flex items-start gap-3">
                  <span className="mt-0.5 flex h-8 w-8 shrink-0 items-center justify-center rounded-lg bg-background/8 border border-background/10">
                    <Icon className="h-4 w-4 text-primary" />
                  </span>
                  <div>
                    <p className="text-[11px] font-semibold text-background/40 uppercase tracking-wider mb-0.5">
                      {label}
                    </p>
                    <p className="text-sm text-background/75 leading-relaxed whitespace-pre-line">
                      {value}
                    </p>
                  </div>
                </li>
              ))}
            </ul>

            {/* Emergency line */}
            <div className="mt-5 rounded-lg border border-primary/20 bg-primary/8 px-4 py-3">
              <p className="text-[11px] font-bold text-primary uppercase tracking-wider mb-0.5">
                24/7 Emergency Line
              </p>
              <a
                href="tel:+390818370001"
                className="text-sm font-semibold text-background hover:text-primary transition-colors"
              >
                +39 081 837 0001
              </a>
            </div>
          </div>
        </div>

        {/* ── Bottom Bar ─────────────────────────────────────────────────── */}
        <div className="flex flex-col sm:flex-row items-center justify-between gap-4 py-6 text-xs text-background/40">
          {/* Copyright */}
          <p className="text-center sm:text-left">
            © {new Date().getFullYear()} Azure Yachts S.r.l. All rights
            reserved.{" "}
            <span className="text-background/25">
              · Registered in Italy · VAT IT04583210634
            </span>
          </p>

          {/* Legal Links */}
          <nav className="flex items-center gap-1 flex-wrap justify-center">
            {[
              { label: "Privacy Policy", href: "/privacy" },
              { label: "Terms of Service", href: "/terms" },
              { label: "Cookie Policy", href: "/cookies" },
              { label: "Accessibility", href: "/accessibility" },
              { label: "Sitemap", href: "/sitemap.xml" },
            ].map(({ label, href }, i, arr) => (
              <span key={label} className="flex items-center gap-1">
                <Link
                  href={href}
                  className="hover:text-background transition-colors duration-150 py-1"
                >
                  {label}
                </Link>
                {i < arr.length - 1 && (
                  <span className="text-background/20 select-none">·</span>
                )}
              </span>
            ))}
          </nav>
        </div>

        {/* ── Subdomains Row ─────────────────────────────────────────────── */}
        <div className="border-t border-background/8 py-4 flex flex-wrap items-center justify-center gap-x-5 gap-y-1.5 text-[11px] text-background/30">
          <span className="font-semibold text-background/20 uppercase tracking-wider">
            Part of Azure Group:
          </span>
          {[
            { label: "Booking", href: "https://booking.azureyachts.com" },
            { label: "Charter", href: "https://charter.azureyachts.com" },
            { label: "Management", href: "https://manage.azureyachts.com" },
            { label: "Events", href: "https://events.azureyachts.com" },
            { label: "Crew Portal", href: "https://crew.azureyachts.com" },
          ].map(({ label, href }) => (
            <a
              key={label}
              href={href}
              target="_blank"
              rel="noopener noreferrer"
              className="hover:text-background/60 transition-colors duration-150"
            >
              {label}
            </a>
          ))}
        </div>
      </div>
    </footer>
  );
}