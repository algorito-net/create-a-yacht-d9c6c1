"use client";

import { useState, useEffect, useRef } from "react";
import {
  motion,
  useInView,
  useAnimation,
  AnimatePresence,
} from "framer-motion";
import { Shield, Star, Anchor, Wind, ChevronDown, MapPin, Users, Ruler } from "lucide-react";
import Link from "next/link";

// ─── Animation Variants ────────────────────────────────────────────────────

const fadeUpVariant = {
  hidden: { opacity: 0, y: 40 },
  visible: (delay = 0) => ({
    opacity: 1,
    y: 0,
    transition: { duration: 0.7, ease: [0.25, 0.46, 0.45, 0.94], delay },
  }),
};

const staggerContainer = {
  hidden: {},
  visible: { transition: { staggerChildren: 0.12, delayChildren: 0.1 } },
};

const cardVariant = {
  hidden: { opacity: 0, y: 36 },
  visible: {
    opacity: 1,
    y: 0,
    transition: { duration: 0.6, ease: [0.25, 0.46, 0.45, 0.94] },
  },
};

const scaleVariant = {
  hidden: { opacity: 0, scale: 0.92 },
  visible: {
    opacity: 1,
    scale: 1,
    transition: { duration: 0.7, ease: [0.25, 0.46, 0.45, 0.94] },
  },
};

// ─── Custom Hook: Count Up ─────────────────────────────────────────────────

function useCountUp(target: number, duration = 1800, enabled = false) {
  const [count, setCount] = useState(0);
  useEffect(() => {
    if (!enabled) return;
    let start = 0;
    const step = target / (duration / 16);
    const timer = setInterval(() => {
      start += step;
      if (start >= target) {
        setCount(target);
        clearInterval(timer);
      } else {
        setCount(Math.floor(start));
      }
    }, 16);
    return () => clearInterval(timer);
  }, [target, duration, enabled]);
  return count;
}

// ─── Stat Item ─────────────────────────────────────────────────────────────

function StatItem({
  prefix = "",
  target,
  suffix = "",
  label,
  enabled,
}: {
  prefix?: string;
  target: number;
  suffix?: string;
  label: string;
  enabled: boolean;
}) {
  const count = useCountUp(target, 1600, enabled);
  return (
    <div className="flex flex-col items-center gap-1 px-6 py-4">
      <span className="text-4xl font-extrabold tracking-tight text-primary-foreground">
        {prefix}
        {count}
        {suffix}
      </span>
      <span className="text-sm font-medium text-primary-foreground/70 uppercase tracking-widest">
        {label}
      </span>
    </div>
  );
}

// ─── Yacht Card ────────────────────────────────────────────────────────────

interface Yacht {
  name: string;
  type: string;
  pricePerDay: number;
  guests: number;
  lengthFt: number;
  location: string;
  image: string;
}

function YachtCard({ yacht }: { yacht: Yacht }) {
  return (
    <motion.div
      variants={cardVariant}
      className="snap-start flex-shrink-0 w-[320px] sm:w-[360px] rounded-2xl border border-border bg-card shadow-sm hover:shadow-lg hover:scale-[1.02] transition-all duration-300 overflow-hidden group"
    >
      <div className="relative h-52 overflow-hidden">
        <img
          src={yacht.image}
          alt={`${yacht.name} luxury yacht`}
          className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500"
        />
        <div className="absolute inset-0 bg-gradient-to-t from-background/80 via-transparent to-transparent" />
        <span className="absolute top-3 left-3 rounded-full bg-primary/90 text-primary-foreground text-xs font-semibold px-3 py-1 backdrop-blur-sm">
          {yacht.type}
        </span>
        <span className="absolute top-3 right-3 rounded-full bg-background/80 text-foreground text-xs font-bold px-3 py-1 backdrop-blur-sm border border-border">
          ${yacht.pricePerDay.toLocaleString()}/day
        </span>
      </div>
      <div className="p-5 space-y-3">
        <h3 className="text-lg font-bold text-foreground">{yacht.name}</h3>
        <div className="flex items-center gap-1.5 text-muted-foreground text-sm">
          <MapPin className="w-3.5 h-3.5 text-primary" />
          <span>{yacht.location}</span>
        </div>
        <div className="flex items-center gap-4 text-sm text-muted-foreground pt-1 border-t border-border">
          <span className="flex items-center gap-1.5">
            <Users className="w-3.5 h-3.5 text-primary" />
            {yacht.guests} guests
          </span>
          <span className="flex items-center gap-1.5">
            <Ruler className="w-3.5 h-3.5 text-primary" />
            {yacht.lengthFt} ft
          </span>
        </div>
        <Link
          href="/fleet"
          className="block w-full text-center rounded-lg bg-primary text-primary-foreground px-4 py-2.5 text-sm font-semibold transition-all hover:opacity-90 active:scale-95 mt-2"
        >
          View Details
        </Link>
      </div>
    </motion.div>
  );
}

// ─── Section Wrapper ───────────────────────────────────────────────────────

function SectionWrapper({
  children,
  className = "",
}: {
  children: React.ReactNode;
  className?: string;
}) {
  const ref = useRef(null);
  const isInView = useInView(ref, { once: true, margin: "-80px" });
  return (
    <motion.section
      ref={ref}
      initial="hidden"
      animate={isInView ? "visible" : "hidden"}
      className={className}
    >
      {children}
    </motion.section>
  );
}

// ─── Data ──────────────────────────────────────────────────────────────────

const YACHTS: Yacht[] = [
  {
    name: "Azure Horizon",
    type: "Motor Yacht",
    pricePerDay: 18500,
    guests: 12,
    lengthFt: 112,
    location: "Monaco, France",
    image: "https://picsum.photos/seed/azure-horizon/600/400",
  },
  {
    name: "Crystal Serenity",
    type: "Sailing Yacht",
    pricePerDay: 9800,
    guests: 8,
    lengthFt: 78,
    location: "Santorini, Greece",
    image: "https://picsum.photos/seed/crystal-serenity/600/400",
  },
  {
    name: "Midnight Voyager",
    type: "Superyacht",
    pricePerDay: 32000,
    guests: 20,
    lengthFt: 158,
    location: "Miami, USA",
    image: "https://picsum.photos/seed/midnight-voyager/600/400",
  },
];

const WHY_ITEMS = [
  {
    icon: Shield,
    title: "Fully Insured",
    desc: "Every charter is fully covered with comprehensive maritime insurance for complete peace of mind.",
  },
  {
    icon: Star,
    title: "Curated Fleet",
    desc: "Every vessel is handpicked and rigorously inspected to meet our uncompromising luxury standards.",
  },
  {
    icon: Anchor,
    title: "Expert Crew",
    desc: "Our certified captains and crew bring decades of experience to every voyage, worldwide.",
  },
  {
    icon: Wind,
    title: "Any Destination",
    desc: "From the Mediterranean to the Caribbean — we arrange bespoke itineraries to any port of call.",
  },
];

const DESTINATIONS = [
  { name: "Santorini, Greece", image: "https://picsum.photos/seed/santorini-greece/400/300" },
  { name: "Amalfi Coast, Italy", image: "https://picsum.photos/seed/amalfi-coast/400/300" },
  { name: "French Riviera", image: "https://picsum.photos/seed/french-riviera/400/300" },
  { name: "The Maldives", image: "https://picsum.photos/seed/maldives-ocean/400/300" },
  { name: "Caribbean Islands", image: "https://picsum.photos/seed/caribbean-islands/400/300" },
  { name: "Dubrovnik, Croatia", image: "https://picsum.photos/seed/dubrovnik-croatia/400/300" },
];

const TESTIMONIALS = [
  {
    name: "James & Sarah M.",
    location: "United Kingdom",
    quote:
      "An absolutely breathtaking experience from start to finish. The crew was impeccable, the yacht was immaculate, and the Amalfi coastline took our breath away every single day.",
    avatar: "https://picsum.photos/seed/testimonial-james/80/80",
    stars: 5,
  },
  {
    name: "Elena Vasquez",
    location: "Spain",
    quote:
      "LuxeWave exceeded every single expectation I had. The level of personalised service, the attention to detail, and the sheer beauty of the vessel made it worth every penny.",
    avatar: "https://picsum.photos/seed/testimonial-elena/80/80",
    stars: 5,
  },
  {
    name: "Robert Chen",
    location: "Singapore",
    quote:
      "Our Mediterranean voyage was the stuff of dreams. LuxeWave handled every detail flawlessly — from the custom menu to the secret coves. We are already planning our return.",
    avatar: "https://picsum.photos/seed/testimonial-robert/80/80",
    stars: 5,
  },
];

// ─── Page Component ────────────────────────────────────────────────────────

export default function HomePage() {
  // Stats inview
  const statsRef = useRef(null);
  const statsInView = useInView(statsRef, { once: true, margin: "-60px" });

  return (
    <main className="overflow-x-hidden">
      {/* ── 1. HERO ── */}
      <section className="relative h-screen min-h-[600px] flex items-center justify-center overflow-hidden">
        {/* Background Image */}
        <div
          className="absolute inset-0 bg-cover bg-center bg-no-repeat scale-105"
          style={{
            backgroundImage:
              "url('https://picsum.photos/seed/yacht-ocean/1920/1080')",
          }}
        />
        {/* Overlay */}
        <div className="absolute inset-0 bg-background/65" />

        {/* Content */}
        <div className="relative z-10 max-w-4xl mx-auto px-6 text-center flex flex-col items-center gap-6">
          {/* Badge */}
          <motion.div
            custom={0}
            variants={fadeUpVariant}
            initial="hidden"
            animate="visible"
          >
            <span className="inline-flex items-center gap-2 rounded-full border border-primary/40 bg-primary/10 text-primary px-4 py-1.5 text-xs font-semibold uppercase tracking-widest backdrop-blur-sm">
              ⚓ Premium Yacht Charters
            </span>
          </motion.div>

          {/* Headline */}
          <motion.h1
            custom={0.2}
            variants={fadeUpVariant}
            initial="hidden"
            animate="visible"
            className="text-5xl sm:text-6xl md:text-7xl font-extrabold text-foreground leading-[1.08] tracking-tight"
          >
            Set Sail in{" "}
            <span className="text-primary">Absolute Luxury</span>
          </motion.h1>

          {/* Subtitle */}
          <motion.p
            custom={0.4}
            variants={fadeUpVariant}
            initial="hidden"
            animate="visible"
            className="max-w-2xl text-lg md:text-xl text-muted-foreground leading-relaxed"
          >
            Discover the world's most breathtaking coastlines aboard a handpicked
            fleet of superyachts. Bespoke itineraries. Expert crew. Memories that last
            a lifetime.
          </motion.p>

          {/* CTA Buttons */}
          <motion.div
            custom={0.6}
            variants={fadeUpVariant}
            initial="hidden"
            animate="visible"
            className="flex flex-col sm:flex-row items-center gap-4 mt-2"
          >
            <Link
              href="/fleet"
              className="rounded-lg bg-primary text-primary-foreground px-8 py-3.5 text-base font-semibold shadow-lg hover:opacity-90 active:scale-95 transition-all duration-200"
            >
              Browse Fleet
            </Link>
            <Link
              href="/booking"
              className="rounded-lg border border-border bg-background/50 text-foreground backdrop-blur-sm px-8 py-3.5 text-base font-semibold hover:bg-card active:scale-95 transition-all duration-200"
            >
              Book Now
            </Link>
          </motion.div>
        </div>

        {/* Scroll Indicator */}
        <motion.div
          className="absolute bottom-8 left-1/2 -translate-x-1/2 flex flex-col items-center gap-1 text-muted-foreground"
          initial={{ opacity: 0 }}
          animate={{ opacity: 1, y: [0, 8, 0] }}
          transition={{ delay: 1.2, duration: 1.8, repeat: Infinity, ease: "easeInOut" }}
        >
          <span className="text-xs font-medium uppercase tracking-widest">Scroll</span>
          <ChevronDown className="w-5 h-5" />
        </motion.div>
      </section>

      {/* ── 2. STATS BAR ── */}
      <div ref={statsRef} className="bg-primary py-6">
        <div className="max-w-5xl mx-auto px-6">
          <div className="grid grid-cols-2 md:grid-cols-4 divide-y md:divide-y-0 divide-primary-foreground/20 md:divide-x">
            <StatItem target={50} suffix="+" label="Luxury Yachts" enabled={statsInView} />
            <StatItem target={12} label="Destinations" enabled={statsInView} />
            <StatItem target={5000} suffix="+" label="Charters Completed" enabled={statsInView} />
            <StatItem prefix="4." target={9} suffix="★" label="Average Rating" enabled={statsInView} />
          </div>
        </div>
      </div>

      {/* ── 3. FEATURED YACHTS ── */}
      <SectionWrapper className="py-24 px-6 bg-background">
        <div className="max-w-7xl mx-auto">
          <motion.div variants={fadeUpVariant} custom={0} className="mb-12 text-center">
            <p className="text-primary text-sm font-semibold uppercase tracking-widest mb-3">
              Our Fleet
            </p>
            <h2 className="text-4xl md:text-5xl font-extrabold text-foreground">
              Featured Yachts
            </h2>
            <p className="mt-4 text-muted-foreground max-w-xl mx-auto text-lg">
              Explore our most sought-after vessels, each a masterpiece of design and engineering.
            </p>
          </motion.div>

          {/* Horizontal Scroll */}
          <motion.div
            variants={staggerContainer}
            className="flex gap-6 overflow-x-auto snap-x snap-mandatory pb-6 -mx-2 px-2 scrollbar-thin"
            style={{ scrollbarWidth: "none" }}
          >
            {YACHTS.map((yacht) => (
              <YachtCard key={yacht.name} yacht={yacht} />
            ))}
          </motion.div>

          <motion.div variants={fadeUpVariant} custom={0.3} className="mt-10 text-center">
            <Link
              href="/fleet"
              className="inline-flex items-center gap-2 rounded-lg border border-border bg-card text-foreground px-7 py-3 text-sm font-semibold hover:bg-muted active:scale-95 transition-all"
            >
              View Full Fleet →
            </Link>
          </motion.div>
        </div>
      </SectionWrapper>

      {/* ── 4. WHY CHOOSE US ── */}
      <SectionWrapper className="py-24 px-6 bg-muted">
        <div className="max-w-7xl mx-auto">
          <motion.div variants={fadeUpVariant} custom={0} className="mb-14 text-center">
            <p className="text-primary text-sm font-semibold uppercase tracking-widest mb-3">
              Our Promise
            </p>
            <h2 className="text-4xl md:text-5xl font-extrabold text-foreground">
              Why Choose LuxeWave
            </h2>
            <p className="mt-4 text-muted-foreground max-w-xl mx-auto text-lg">
              We don't just charter yachts — we craft extraordinary maritime experiences.
            </p>
          </motion.div>

          <motion.div
            variants={staggerContainer}
            className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6"
          >
            {WHY_ITEMS.map(({ icon: Icon, title, desc }) => (
              <motion.div
                key={title}
                variants={cardVariant}
                className="rounded-2xl border border-border bg-card p-6 flex flex-col gap-4 hover:shadow-md hover:scale-[1.02] transition-all duration-300"
              >
                <div className="w-12 h-12 rounded-xl bg-primary/10 flex items-center justify-center">
                  <Icon className="w-6 h-6 text-primary" />
                </div>
                <h3 className="text-lg font-bold text-foreground">{title}</h3>
                <p className="text-sm text-muted-foreground leading-relaxed">{desc}</p>
              </motion.div>
            ))}
          </motion.div>
        </div>
      </SectionWrapper>

      {/* ── 5. DESTINATIONS ── */}
      <SectionWrapper className="py-24 px-6 bg-background">
        <div className="max-w-7xl mx-auto">
          <motion.div variants={fadeUpVariant} custom={0} className="mb-12 text-center">
            <p className="text-primary text-sm font-semibold uppercase tracking-widest mb-3">
              Set Your Course
            </p>
            <h2 className="text-4xl md:text-5xl font-extrabold text-foreground">
              Explore Destinations
            </h2>
            <p className="mt-4 text-muted-foreground max-w-xl mx-auto text-lg">
              From sun-drenched Greek islands to turquoise Caribbean waters — your perfect
              horizon awaits.
            </p>
          </motion.div>

          <motion.div
            variants={staggerContainer}
            className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-5"
          >
            {DESTINATIONS.map(({ name, image }) => (
              <motion.div
                key={name}
                variants={cardVariant}
                className="relative rounded-2xl overflow-hidden h-56 group cursor-pointer"
              >
                <img
                  src={image}
                  alt={`${name} yacht destination`}
                  className="w-full h-full object-cover group-hover:scale-110 transition-transform duration-700"
                />
                <div className="absolute inset-0 bg-gradient-to-t from-background/80 via-background/20 to-transparent" />
                <div className="absolute bottom-0 left-0 right-0 p-5 flex items-end justify-between">
                  <div>
                    <p className="text-primary-foreground font-bold text-lg leading-tight drop-shadow">
                      {name}
                    </p>
                    <p className="text-primary-foreground/70 text-xs font-medium flex items-center gap-1 mt-0.5">
                      <MapPin className="w-3 h-3" /> Charter Available
                    </p>
                  </div>
                  <span className="rounded-full bg-primary/90 text-primary-foreground text-xs font-semibold px-3 py-1 backdrop-blur-sm">
                    Explore →
                  </span>
                </div>
              </motion.div>
            ))}
          </motion.div>
        </div>
      </SectionWrapper>

      {/* ── 6. TESTIMONIALS ── */}
      <SectionWrapper className="py-24 px-6 bg-muted">
        <div className="max-w-7xl mx-auto">
          <motion.div variants={fadeUpVariant} custom={0} className="mb-14 text-center">
            <p className="text-primary text-sm font-semibold uppercase tracking-widest mb-3">
              Guest Stories
            </p>
            <h2 className="text-4xl md:text-5xl font-extrabold text-foreground">
              What Our Guests Say
            </h2>
            <p className="mt-4 text-muted-foreground max-w-xl mx-auto text-lg">
              Thousands of discerning travellers have trusted LuxeWave for their
              most cherished voyages.
            </p>
          </motion.div>

          <motion.div
            variants={staggerContainer}
            className="grid grid-cols-1 md:grid-cols-3 gap-6"
          >
            {TESTIMONIALS.map(({ name, location, quote, avatar, stars }) => (
              <motion.div
                key={name}
                variants={cardVariant}
                className="rounded-2xl border border-border bg-card p-6 flex flex-col gap-4 hover:shadow-md transition-shadow duration-300"
              >
                {/* Stars */}
                <div className="flex gap-1">
                  {Array.from({ length: stars }).map((_, i) => (
                    <Star
                      key={i}
                      className="w-4 h-4 text-primary fill-primary"
                    />
                  ))}
                </div>

                {/* Quote */}
                <p className="text-muted-foreground text-sm leading-relaxed flex-1">
                  &ldquo;{quote}&rdquo;
                </p>

                {/* Author */}
                <div className="flex items-center gap-3 pt-4 border-t border-border">
                  <img
                    src={avatar}
                    alt={`${name} profile photo`}
                    className="w-10 h-10 rounded-full object-cover border border-border"
                  />
                  <div>
                    <p className="text-foreground font-semibold text-sm">{name}</p>
                    <p className="text-muted-foreground text-xs">{location}</p>
                  </div>
                </div>
              </motion.div>
            ))}
          </motion.div>
        </div>
      </SectionWrapper>

      {/* ── 7. CTA BANNER ── */}
      <SectionWrapper className="py-24 px-6 bg-primary">
        <div className="max-w-4xl mx-auto text-center">
          <motion.div variants={scaleVariant} className="flex flex-col items-center gap-6">
            <span className="inline-block text-4xl">⛵</span>
            <h2 className="text-4xl md:text-5xl font-extrabold text-primary-foreground leading-tight">
              Ready to Set Sail?
            </h2>
            <p className="text-primary-foreground/75 text-lg max-w-xl leading-relaxed">
              Contact our charter specialists for a bespoke experience tailored
              to your every desire. Your dream voyage is just one call away.
            </p>
            <div className="flex flex-col sm:flex-row items-center gap-4 mt-2">
              <Link
                href="/contact"
                className="rounded-lg bg-background text-foreground px-8 py-3.5 text-base font-semibold hover:opacity-90 active:scale-95 transition-all shadow-lg"
              >
                Plan Your Voyage
              </Link>
              <Link
                href="/fleet"
                className="rounded-lg border border-primary-foreground/30 text-primary-foreground px-8 py-3.5 text-base font-semibold hover:bg-primary-foreground/10 active:scale-95 transition-all"
              >
                View Full Fleet
              </Link>
            </div>
          </motion.div>
        </div>
      </SectionWrapper>
    </main>
  );
}