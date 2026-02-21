"use client";

import { useState } from "react";
import Link from "next/link";
import { motion } from "framer-motion";
import { Heart, Users, Star } from "lucide-react";
import { cn } from "@/lib/utils";

interface YachtCardProps {
  id: string | number;
  name: string;
  type: string;
  capacity: number;
  pricePerDay: number;
  rating: number;
  reviewCount: number;
  imageUrl: string;
  featured?: boolean;
}

function StarRating({ rating, reviewCount }: { rating: number; reviewCount: number }) {
  const stars = Array.from({ length: 5 }, (_, i) => {
    const filled = i < Math.floor(rating);
    const half = !filled && i < rating;
    return { filled, half, index: i };
  });

  return (
    <div className="flex items-center gap-1.5">
      <div className="flex items-center gap-0.5">
        {stars.map(({ filled, half, index }) => (
          <span key={index} className="relative inline-flex">
            <Star
              size={14}
              className="text-muted-foreground"
              strokeWidth={1.5}
            />
            {(filled || half) && (
              <span
                className="absolute inset-0 overflow-hidden"
                style={{ width: half ? "50%" : "100%" }}
              >
                <Star
                  size={14}
                  className="text-primary fill-primary"
                  strokeWidth={1.5}
                />
              </span>
            )}
          </span>
        ))}
      </div>
      <span className="text-xs text-muted-foreground font-medium">
        {rating.toFixed(1)}{" "}
        <span className="text-muted-foreground/70">({reviewCount})</span>
      </span>
    </div>
  );
}

export default function YachtCard({
  id,
  name,
  type,
  capacity,
  pricePerDay,
  rating,
  reviewCount,
  imageUrl,
  featured = false,
}: YachtCardProps) {
  const [isFavorited, setIsFavorited] = useState(false);

  return (
    <motion.div
      initial={{ opacity: 0, y: 24 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.45, ease: [0.25, 0.46, 0.45, 0.94] }}
      whileHover={{ scale: 1.02 }}
      className={cn(
        "relative rounded-2xl border border-border bg-card shadow-sm hover:shadow-lg transition-all duration-300 overflow-hidden flex flex-col",
        "font-[Space_Grotesk,sans-serif]"
      )}
    >
      {/* Image Container */}
      <div className="relative w-full aspect-[4/3] overflow-hidden">
        <img
          src={imageUrl}
          alt={`${name} yacht`}
          className="w-full h-full object-cover transition-transform duration-500 group-hover:scale-105"
          loading="lazy"
        />

        {/* Bottom gradient overlay */}
        <div
          className="absolute inset-0 pointer-events-none"
          style={{
            background:
              "linear-gradient(to top, hsl(var(--foreground) / 0.65) 0%, hsl(var(--foreground) / 0.15) 45%, transparent 100%)",
          }}
        />

        {/* Featured Ribbon — top-left diagonal */}
        {featured && (
          <div
            className="absolute top-0 left-0 overflow-hidden w-28 h-28 pointer-events-none"
            aria-label="Featured"
          >
            <div
              className={cn(
                "absolute bg-primary text-primary-foreground text-[10px] font-bold tracking-widest uppercase",
                "flex items-center justify-center"
              )}
              style={{
                width: "140px",
                top: "22px",
                left: "-30px",
                transform: "rotate(-45deg)",
                padding: "4px 0",
                boxShadow: "0 2px 6px hsl(var(--foreground) / 0.25)",
              }}
            >
              FEATURED
            </div>
          </div>
        )}

        {/* Favorite Button — top-right */}
        <button
          onClick={() => setIsFavorited((prev) => !prev)}
          aria-label={isFavorited ? "Remove from favorites" : "Add to favorites"}
          className={cn(
            "absolute top-3 right-3 z-10 flex items-center justify-center",
            "w-8 h-8 rounded-full backdrop-blur-sm border border-border/40",
            "bg-card/70 hover:bg-card transition-colors duration-200 cursor-pointer"
          )}
        >
          <motion.div
            animate={{ scale: isFavorited ? [1, 1.35, 1] : 1 }}
            transition={{ duration: 0.3, ease: "easeOut" }}
          >
            <Heart
              size={16}
              strokeWidth={2}
              className={cn(
                "transition-colors duration-200",
                isFavorited
                  ? "fill-primary text-primary"
                  : "text-foreground fill-transparent"
              )}
            />
          </motion.div>
        </button>

        {/* Type Badge — bottom-left over image */}
        <div className="absolute bottom-3 left-3 z-10">
          <span
            className={cn(
              "bg-accent text-accent-foreground text-[11px] font-semibold uppercase tracking-wider",
              "px-2.5 py-1 rounded-full"
            )}
          >
            {type}
          </span>
        </div>
      </div>

      {/* Card Body */}
      <div className="flex flex-col flex-1 p-4 gap-3">
        {/* Name */}
        <h3 className="text-foreground text-lg font-bold leading-snug tracking-tight line-clamp-1">
          {name}
        </h3>

        {/* Capacity + Rating row */}
        <div className="flex items-center justify-between gap-2">
          <div className="flex items-center gap-1.5 text-muted-foreground">
            <Users size={14} strokeWidth={2} className="shrink-0" />
            <span className="text-xs font-medium">
              Up to {capacity} guests
            </span>
          </div>
          <StarRating rating={rating} reviewCount={reviewCount} />
        </div>

        {/* Divider */}
        <div className="h-px bg-border" />

        {/* Price + CTA row */}
        <div className="flex items-center justify-between gap-3 mt-auto">
          <div className="flex flex-col">
            <span className="text-[11px] text-muted-foreground font-medium uppercase tracking-wider">
              From
            </span>
            <div className="flex items-baseline gap-1">
              <span className="text-foreground text-xl font-bold">
                ${pricePerDay.toLocaleString()}
              </span>
              <span className="text-muted-foreground text-xs font-medium">
                / day
              </span>
            </div>
          </div>

          <Link
            href={`/yachts/${id}`}
            className={cn(
              "inline-flex items-center justify-center",
              "bg-primary text-primary-foreground",
              "text-sm font-semibold rounded-xl",
              "px-4 py-2",
              "hover:opacity-90 active:opacity-80 transition-opacity duration-150",
              "whitespace-nowrap"
            )}
          >
            View Details
          </Link>
        </div>
      </div>
    </motion.div>
  );
}