"use client";

import { useEffect, useRef, useState } from "react";

const teamMembers = [
  {
    id: 1,
    name: "Alexander Voss",
    role: "Founder & CEO",
    bio: "Former Olympic sailor with 25 years in luxury maritime hospitality.",
    avatar: "https://picsum.photos/seed/person-1/400/400",
  },
  {
    id: 2,
    name: "Isabelle Moreau",
    role: "Chief Operations Officer",
    bio: "Brings 15 years of superyacht management across Mediterranean fleets.",
    avatar: "https://picsum.photos/seed/person-2/400/400",
  },
  {
    id: 3,
    name: "Marco Delgado",
    role: "Head of Fleet & Engineering",
    bio: "Certified naval architect, overseeing maintenance of our entire fleet.",
    avatar: "https://picsum.photos/seed/person-3/400/400",
  },
  {
    id: 4,
    name: "Priya Nair",
    role: "Director of Guest Experience",
    bio: "Hospitality veteran curating bespoke journeys for discerning clientele.",
    avatar: "https://picsum.photos/seed/person-4/400/400",
  },
  {
    id: 5,
    name: "James Whitfield",
    role: "Chief Financial Officer",
    bio: "Financial strategist with deep roots in luxury travel and asset management.",
    avatar: "https://picsum.photos/seed/person-5/400/400",
  },
  {
    id: 6,
    name: "Sofia Andersen",
    role: "Head of Sustainability",
    bio: "Marine biologist turned eco-innovation leader championing ocean preservation.",
    avatar: "https://picsum.photos/seed/person-6/400/400",
  },
];

const stats = [
  { label: "Yachts in Fleet", value: "48", suffix: "+" },
  { label: "Years of Excellence", value: "22", suffix: "" },
  { label: "Happy Voyages", value: "12K", suffix: "+" },
  { label: "Destinations", value: "90", suffix: "+" },
  { label: "Crew Members", value: "340", suffix: "+" },
  { label: "Countries Served", value: "38", suffix: "" },
];

const certifications = [
  { name: "ISO 9001 Certified", icon: "🏅", year: "2024" },
  { name: "MCA Compliant Fleet", icon: "⚓", year: "2023" },
  { name: "Green Marine Award", icon: "🌿", year: "2024" },
  { name: "MYBA Member", icon: "🎖️", year: "Since 2006" },
  { name: "Lloyd's Register", icon: "🔱", year: "2024" },
  { name: "RINA Certified", icon: "🏆", year: "2023" },
];

const partners = [
  "Rolls-Royce Marine",
  "Ferretti Group",
  "Sunseeker",
  "Azimut|Benetti",
  "Princess Yachts",
  "Lürssen",
  "Feadship",
  "Heesen Yachts",
  "Perini Navi",
  "Nautor's Swan",
];

const sustainabilityPledges = [
  {
    icon: "🌊",
    title: "Ocean-First Operations",
    description:
      "Every voyage plan prioritises marine protected areas, with strict no-anchor zones around coral ecosystems.",
  },
  {
    icon: "⚡",
    title: "Hybrid Propulsion Adoption",
    description:
      "30% of our fleet now features hybrid electric engines. We target 100% by 2030 across all vessels.",
  },
  {
    icon: "♻️",
    title: "Zero Single-Use Plastics",
    description:
      "All onboard consumables are biodegradable or reusable. We've eliminated over 2 million plastic items annually.",
  },
  {
    icon: "🐬",
    title: "Marine Life Partnership",
    description:
      "We collaborate with WWF and Oceana to fund coral reef restoration and cetacean monitoring programs.",
  },
];

export default function AboutPage() {
  const carouselRef = useRef<HTMLDivElement>(null);
  const [carouselOffset, setCarouselOffset] = useState(0);
  const [isPaused, setIsPaused] = useState(false);

  useEffect(() => {
    if (isPaused) return;
    const interval = setInterval(() => {
      setCarouselOffset((prev) => {
        const next = prev + 1;
        const totalWidth = partners.length * 200;
        return next >= totalWidth ? 0 : next;
      });
    }, 20);
    return () => clearInterval(interval);
  }, [isPaused]);

  return (
    <main
      className="min-h-screen bg-background text-foreground"
      style={{ fontFamily: "'Plus Jakarta Sans', sans-serif" }}
    >
      {/* Google Font Import */}
      <style>{`@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:ital,wght@0,300;0,400;0,500;0,600;0,700;0,800;1,400&family=Playfair+Display:ital,wght@0,700;1,700&display=swap');`}</style>

      {/* ── Hero Banner ── */}
      <section className="relative h-[600px] overflow-hidden">
        <img
          src="https://picsum.photos/seed/luxury-marina/1920/600"
          alt="Luxury marina at sunset with premium yachts moored in calm waters"
          className="absolute inset-0 w-full h-full object-cover object-center"
        />
        <div className="absolute inset-0 bg-gradient-to-b from-background/30 via-background/50 to-background" />
        <div className="relative z-10 flex flex-col items-center justify-center h-full text-center px-6 animate-in fade-in slide-in-from-bottom-4 duration-700">
          <span className="inline-flex items-center gap-2 rounded-full border border-primary/30 bg-primary/10 px-4 py-1.5 text-xs font-semibold uppercase tracking-widest text-primary mb-6">
            ⚓ Est. 2003 — Monaco
          </span>
          <h1
            className="text-5xl md:text-7xl font-bold text-foreground mb-6 leading-tight"
            style={{ fontFamily: "'Playfair Display', serif" }}
          >
            Our Story,{" "}
            <em className="text-primary not-italic">Our Sea</em>
          </h1>
          <p className="max-w-2xl text-lg md:text-xl text-muted-foreground leading-relaxed">
            Born from a lifelong love of the ocean, Azzura Yachts has spent two
            decades crafting extraordinary maritime experiences for the world's
            most discerning voyagers.
          </p>
        </div>
      </section>

      {/* ── Company Story ── */}
      <section className="py-24 px-6">
        <div className="max-w-7xl mx-auto">
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-16 items-center">
            <div className="animate-in fade-in slide-in-from-bottom-4 duration-500">
              <span className="text-primary text-sm font-semibold uppercase tracking-widest">
                Our Heritage
              </span>
              <h2
                className="text-4xl md:text-5xl font-bold text-foreground mt-3 mb-6 leading-tight"
                style={{ fontFamily: "'Playfair Display', serif" }}
              >
                Two Decades of{" "}
                <span className="text-primary">Maritime Mastery</span>
              </h2>
              <div className="space-y-5 text-muted-foreground text-base leading-relaxed">
                <p>
                  It began on a sun-drenched dock in Monaco in 2003. Alexander
                  Voss, a decorated offshore racing captain, looked out at the
                  glittering Mediterranean and envisioned something the industry
                  had never seen: a yacht rental company where every vessel was
                  not just a charter, but a life-changing journey.
                </p>
                <p>
                  From our first single-vessel operation, we grew vessel by
                  vessel, destination by destination — from the Côte d'Azur to
                  the Greek Isles, from the Turkish Riviera to the Caribbean
                  archipelagos. Each expansion was driven by one unwavering
                  principle: <strong className="text-foreground">uncompromising excellence</strong> at
                  every touchpoint.
                </p>
                <p>
                  Today, Azzura Yachts commands a fleet of 48 world-class
                  vessels, a crew of 340 maritime professionals, and a
                  reputation that precedes us across 38 countries. We don't just
                  rent yachts — we orchestrate memories that last a lifetime.
                </p>
              </div>
              <div className="mt-8 flex flex-wrap gap-4">
                <div className="rounded-2xl border border-border bg-card px-6 py-4 text-center shadow-sm">
                  <div className="text-3xl font-bold text-primary">2003</div>
                  <div className="text-xs text-muted-foreground mt-1">Founded in Monaco</div>
                </div>
                <div className="rounded-2xl border border-border bg-card px-6 py-4 text-center shadow-sm">
                  <div className="text-3xl font-bold text-primary">48</div>
                  <div className="text-xs text-muted-foreground mt-1">Vessels Worldwide</div>
                </div>
                <div className="rounded-2xl border border-border bg-card px-6 py-4 text-center shadow-sm">
                  <div className="text-3xl font-bold text-primary">#1</div>
                  <div className="text-xs text-muted-foreground mt-1">Rated in Europe</div>
                </div>
              </div>
            </div>
            <div className="relative">
              <div className="rounded-2xl overflow-hidden shadow-2xl hover:scale-[1.02] transition-transform duration-300">
                <img
                  src="https://picsum.photos/seed/yacht-story/800/600"
                  alt="Azzura Yachts founding team aboard original vessel in Monaco harbour"
                  className="w-full h-full object-cover"
                />
              </div>
              <div className="absolute -bottom-6 -left-6 rounded-2xl border border-border bg-card p-5 shadow-xl">
                <div className="flex items-center gap-3">
                  <div className="text-3xl">🏆</div>
                  <div>
                    <div className="text-sm font-bold text-foreground">World's Best Charter</div>
                    <div className="text-xs text-muted-foreground">Condé Nast Traveller 2024</div>
                  </div>
                </div>
              </div>
              <div className="absolute -top-6 -right-6 rounded-2xl border border-border bg-card p-5 shadow-xl">
                <div className="flex items-center gap-3">
                  <div className="text-3xl">⭐</div>
                  <div>
                    <div className="text-sm font-bold text-foreground">4.97 / 5.0</div>
                    <div className="text-xs text-muted-foreground">12,000+ reviews</div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* ── Fleet Stats ── */}
      <section className="py-20 px-6 bg-card border-y border-border">
        <div className="max-w-7xl mx-auto">
          <div className="text-center mb-14">
            <span className="text-primary text-sm font-semibold uppercase tracking-widest">
              By the Numbers
            </span>
            <h2
              className="text-4xl font-bold text-foreground mt-3"
              style={{ fontFamily: "'Playfair Display', serif" }}
            >
              A Legacy Built on Scale & Precision
            </h2>
          </div>
          <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-6">
            {stats.map((stat, i) => (
              <div
                key={i}
                className="rounded-2xl border border-border bg-background p-6 text-center shadow-sm hover:shadow-md hover:scale-[1.02] transition-all duration-200 animate-in fade-in duration-500"
                style={{ animationDelay: `${i * 80}ms` }}
              >
                <div className="text-4xl font-extrabold text-primary leading-none">
                  {stat.value}
                  <span className="text-2xl">{stat.suffix}</span>
                </div>
                <div className="text-xs text-muted-foreground mt-2 font-medium">
                  {stat.label}
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* ── Team Grid ── */}
      <section className="py-24 px-6">
        <div className="max-w-7xl mx-auto">
          <div className="text-center mb-14">
            <span className="text-primary text-sm font-semibold uppercase tracking-widest">
              The People Behind the Helm
            </span>
            <h2
              className="text-4xl md:text-5xl font-bold text-foreground mt-3 mb-4"
              style={{ fontFamily: "'Playfair Display', serif" }}
            >
              Meet Our Leadership Team
            </h2>
            <p className="text-muted-foreground max-w-xl mx-auto text-base">
              Visionaries, mariners, and hospitality pioneers united by a shared
              passion for extraordinary ocean experiences.
            </p>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
            {teamMembers.map((member, i) => (
              <div
                key={member.id}
                className="group rounded-2xl border border-border bg-card shadow-sm hover:shadow-md hover:scale-[1.02] transition-all duration-200 overflow-hidden animate-in fade-in slide-in-from-bottom-4 duration-500"
                style={{ animationDelay: `${i * 100}ms` }}
              >
                <div className="relative overflow-hidden h-64">
                  <img
                    src={member.avatar}
                    alt={`Portrait of ${member.name}, ${member.role} at Azzura Yachts`}
                    className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500"
                  />
                  <div className="absolute inset-0 bg-gradient-to-t from-background/80 via-transparent to-transparent" />
                </div>
                <div className="p-6">
                  <h3 className="text-lg font-bold text-foreground">{member.name}</h3>
                  <span className="inline-block rounded-full bg-primary/10 text-primary px-3 py-0.5 text-xs font-semibold mt-1 mb-3">
                    {member.role}
                  </span>
                  <p className="text-muted-foreground text-sm leading-relaxed">{member.bio}</p>
                  <div className="flex gap-3 mt-4">
                    {["in", "tw", "em"].map((social) => (
                      <button
                        key={social}
                        className="rounded-lg border border-border bg-background px-3 py-1.5 text-xs font-medium text-muted-foreground hover:text-primary hover:border-primary transition-colors active:scale-95"
                      >
                        {social === "in" ? "LinkedIn" : social === "tw" ? "Twitter" : "Email"}
                      </button>
                    ))}
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* ── Certifications & Awards ── */}
      <section className="py-20 px-6 bg-muted border-y border-border">
        <div className="max-w-7xl mx-auto">
          <div className="text-center mb-14">
            <span className="text-primary text-sm font-semibold uppercase tracking-widest">
              Trust & Accreditation
            </span>
            <h2
              className="text-4xl font-bold text-foreground mt-3 mb-4"
              style={{ fontFamily: "'Playfair Display', serif" }}
            >
              Certifications & Awards
            </h2>
            <p className="text-muted-foreground max-w-lg mx-auto text-sm">
              Our commitment to safety, quality, and environmental responsibility
              is recognized by the world's foremost maritime authorities.
            </p>
          </div>
          <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-5">
            {certifications.map((cert, i) => (
              <div
                key={i}
                className="rounded-2xl border border-border bg-card p-6 text-center shadow-sm hover:shadow-md hover:scale-[1.02] transition-all duration-200 flex flex-col items-center gap-3 animate-in fade-in duration-500"
                style={{ animationDelay: `${i * 80}ms` }}
              >
                <div className="text-4xl">{cert.icon}</div>
                <div>
                  <div className="text-xs font-bold text-foreground leading-snug">{cert.name}</div>
                  <div className="text-xs text-muted-foreground mt-1">{cert.year}</div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* ── Sustainability Pledge ── */}
      <section className="py-24 px-6">
        <div className="max-w-7xl mx-auto">
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-16 items-center">
            <div>
              <span className="text-primary text-sm font-semibold uppercase tracking-widest">
                Our Planet, Our Responsibility
              </span>
              <h2
                className="text-4xl md:text-5xl font-bold text-foreground mt-3 mb-6 leading-tight"
                style={{ fontFamily: "'Playfair Display', serif" }}
              >
                The Azzura{" "}
                <span className="text-primary">Sustainability Pledge</span>
              </h2>
              <p className="text-muted-foreground leading-relaxed mb-8">
                The ocean gives us everything — our livelihood, our wonder, our
                joy. In return, we've made an unconditional promise to protect it
                for generations to come. Every policy, every vessel, every voyage
                is guided by this sacred obligation.
              </p>
              <div className="space-y-5">
                {sustainabilityPledges.map((pledge, i) => (
                  <div
                    key={i}
                    className="flex gap-4 items-start rounded-2xl border border-border bg-card p-5 shadow-sm hover:shadow-md hover:scale-[1.01] transition-all duration-200"
                  >
                    <div className="text-3xl flex-shrink-0">{pledge.icon}</div>
                    <div>
                      <h3 className="font-bold text-foreground text-sm mb-1">{pledge.title}</h3>
                      <p className="text-muted-foreground text-sm leading-relaxed">
                        {pledge.description}
                      </p>
                    </div>
                  </div>
                ))}
              </div>
            </div>
            <div className="relative">
              <div className="rounded-2xl overflow-hidden shadow-2xl hover:scale-[1.02] transition-transform duration-300 aspect-[4/5]">
                <img
                  src="https://picsum.photos/seed/ocean-sustainability/600/750"
                  alt="Crystal clear ocean waters representing Azzura's commitment to marine preservation"
                  className="w-full h-full object-cover"
                />
                <div className="absolute inset-0 bg-gradient-to-t from-background/60 via-transparent to-transparent" />
              </div>
              <div className="absolute bottom-8 left-8 right-8 rounded-2xl border border-border bg-card/90 backdrop-blur-sm p-5 shadow-xl">
                <div className="flex items-center gap-3 mb-3">
                  <div className="text-2xl">🌍</div>
                  <span className="font-bold text-foreground text-sm">Carbon Offset Program</span>
                </div>
                <div className="w-full bg-muted rounded-full h-2 mb-2">
                  <div className="bg-primary h-2 rounded-full" style={{ width: "73%" }} />
                </div>
                <div className="flex justify-between text-xs text-muted-foreground">
                  <span>73% toward 2025 carbon-neutral goal</span>
                  <span>2025</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* ── Partner Brands Carousel ── */}
      <section className="py-20 px-6 bg-card border-t border-border overflow-hidden">
        <div className="max-w-7xl mx-auto mb-12 text-center">
          <span className="text-primary text-sm font-semibold uppercase tracking-widest">
            Trusted Partners
          </span>
          <h2
            className="text-3xl font-bold text-foreground mt-3"
            style={{ fontFamily: "'Playfair Display', serif" }}
          >
            World-Class Brand Alliances
          </h2>
          <p className="text-muted-foreground mt-3 text-sm max-w-md mx-auto">
            We partner exclusively with the most prestigious names in naval
            architecture, engineering, and luxury outfitting.
          </p>
        </div>
        <div
          className="relative overflow-hidden"
          onMouseEnter={() => setIsPaused(true)}
          onMouseLeave={() => setIsPaused(false)}
        >
          {/* Left fade */}
          <div className="pointer-events-none absolute left-0 top-0 bottom-0 w-24 bg-gradient-to-r from-card to-transparent z-10" />
          {/* Right fade */}
          <div className="pointer-events-none absolute right-0 top-0 bottom-0 w-24 bg-gradient-to-l from-card to-transparent z-10" />

          <div
            ref={carouselRef}
            className="flex gap-6"
            style={{
              transform: `translateX(-${carouselOffset}px)`,
              transition: "transform 0.02s linear",
              width: "max-content",
            }}
          >
            {[...partners, ...partners, ...partners].map((partner, i) => (
              <div
                key={i}
                className="flex-shrink-0 w-48 rounded-2xl border border-border bg-background px-6 py-5 text-center shadow-sm hover:shadow-md hover:border-primary/30 hover:scale-[1.02] transition-all duration-200 cursor-pointer"
              >
                <div className="text-2xl mb-2">⚓</div>
                <div className="text-xs font-semibold text-foreground leading-snug">
                  {partner}
                </div>
                <div className="text-xs text-muted-foreground mt-1">Official Partner</div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* ── CTA Strip ── */}
      <section className="py-20 px-6 text-center bg-background border-t border-border">
        <div className="max-w-3xl mx-auto animate-in fade-in slide-in-from-bottom-4 duration-500">
          <h2
            className="text-4xl md:text-5xl font-bold text-foreground mb-5"
            style={{ fontFamily: "'Playfair Display', serif" }}
          >
            Ready to Write Your{" "}
            <span className="text-primary">Ocean Story?</span>
          </h2>
          <p className="text-muted-foreground text-lg mb-8 leading-relaxed">
            Join over 12,000 guests who have trusted Azzura Yachts to deliver
            the voyage of a lifetime. Your horizon awaits.
          </p>
          <div className="flex flex-wrap gap-4 justify-center">
            <a
              href="/yachts"
              className="rounded-lg bg-primary text-primary-foreground px-8 py-3 font-semibold text-sm hover:opacity-90 active:scale-95 transition-all duration-200 shadow-lg"
            >
              Explore Our Fleet →
            </a>
            <a
              href="/contact"
              className="rounded-lg border border-border bg-card text-foreground px-8 py-3 font-semibold text-sm hover:bg-muted active:scale-95 transition-all duration-200"
            >
              Contact Us
            </a>
          </div>
        </div>
      </section>
    </main>
  );
}