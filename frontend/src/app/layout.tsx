import type { Metadata, Viewport } from 'next'
import { Plus_Jakarta_Sans } from 'next/font/google'
import './globals.css'
import { Providers } from '@/components/providers'
import { Navbar } from '@/components/navbar'
import { Footer } from '@/components/footer'

const plusJakartaSans = Plus_Jakarta_Sans({
  subsets: ['latin'],
  weight: ['300', '400', '500', '600', '700', '800'],
  variable: '--font-plus-jakarta-sans',
  display: 'swap',
  preload: true,
})

export const viewport: Viewport = {
  width: 'device-width',
  initialScale: 1,
  themeColor: [
    { media: '(prefers-color-scheme: light)', color: 'hsl(30 30% 98%)' },
    { media: '(prefers-color-scheme: dark)', color: 'hsl(220 40% 6%)' },
  ],
}

export const metadata: Metadata = {
  metadataBase: new URL(
    process.env.NEXT_PUBLIC_SITE_URL ?? 'https://www.luxewaveyachts.com'
  ),
  title: {
    default: 'LuxeWave Yachts — Premium Charter Experiences',
    template: '%s | LuxeWave Yachts',
  },
  description:
    'Discover the pinnacle of maritime luxury with LuxeWave Yachts. Charter world-class superyachts for private escapes, bespoke corporate events, and unforgettable voyages across the Mediterranean, Caribbean, and beyond.',
  keywords: [
    'yacht rental',
    'luxury yacht charter',
    'private yacht',
    'superyacht',
    'boat charter',
    'Mediterranean yacht',
    'Caribbean charter',
    'luxury travel',
    'yacht vacation',
    'LuxeWave Yachts',
  ],
  authors: [{ name: 'LuxeWave Yachts', url: 'https://www.luxewaveyachts.com' }],
  creator: 'LuxeWave Yachts',
  publisher: 'LuxeWave Yachts',
  category: 'Travel & Leisure',
  robots: {
    index: true,
    follow: true,
    googleBot: {
      index: true,
      follow: true,
      'max-video-preview': -1,
      'max-image-preview': 'large',
      'max-snippet': -1,
    },
  },
  openGraph: {
    type: 'website',
    locale: 'en_US',
    url: 'https://www.luxewaveyachts.com',
    siteName: 'LuxeWave Yachts',
    title: 'LuxeWave Yachts — Premium Charter Experiences',
    description:
      'Discover the pinnacle of maritime luxury with LuxeWave Yachts. Charter world-class superyachts for private escapes and unforgettable voyages.',
    images: [
      {
        url: 'https://picsum.photos/seed/luxewave-og-hero/1200/630',
        width: 1200,
        height: 630,
        alt: 'LuxeWave Yachts — Luxury superyacht sailing at sunset on calm waters',
        type: 'image/jpeg',
      },
      {
        url: 'https://picsum.photos/seed/luxewave-og-square/600/600',
        width: 600,
        height: 600,
        alt: 'LuxeWave Yachts — Premium Charter Experiences',
        type: 'image/jpeg',
      },
    ],
  },
  twitter: {
    card: 'summary_large_image',
    site: '@LuxeWaveYachts',
    creator: '@LuxeWaveYachts',
    title: 'LuxeWave Yachts — Premium Charter Experiences',
    description:
      'Discover the pinnacle of maritime luxury. Charter world-class superyachts for private escapes and unforgettable voyages.',
    images: [
      {
        url: 'https://picsum.photos/seed/luxewave-og-hero/1200/630',
        alt: 'LuxeWave Yachts — Luxury superyacht sailing at sunset',
      },
    ],
  },
  icons: {
    icon: [
      { url: '/favicon.ico', sizes: 'any' },
      { url: '/icon.svg', type: 'image/svg+xml' },
      { url: '/favicon-16x16.png', sizes: '16x16', type: 'image/png' },
      { url: '/favicon-32x32.png', sizes: '32x32', type: 'image/png' },
    ],
    apple: [
      { url: '/apple-touch-icon.png', sizes: '180x180', type: 'image/png' },
    ],
    other: [
      {
        rel: 'mask-icon',
        url: '/safari-pinned-tab.svg',
      },
    ],
  },
  manifest: '/site.webmanifest',
  alternates: {
    canonical: 'https://www.luxewaveyachts.com',
    languages: {
      'en-US': 'https://www.luxewaveyachts.com',
      'fr-FR': 'https://fr.luxewaveyachts.com',
      'es-ES': 'https://es.luxewaveyachts.com',
      'it-IT': 'https://it.luxewaveyachts.com',
    },
  },
  other: {
    'msapplication-TileColor': '#1a3a6e',
    'msapplication-config': '/browserconfig.xml',
  },
}

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode
}>) {
  return (
    <html
      lang="en"
      className={`${plusJakartaSans.variable} dark`}
      suppressHydrationWarning
    >
      <head>
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link
          rel="preconnect"
          href="https://fonts.gstatic.com"
          crossOrigin="anonymous"
        />
        <link rel="dns-prefetch" href="https://picsum.photos" />
        <link
          rel="preload"
          href="https://picsum.photos"
          as="image"
          fetchPriority="low"
        />
      </head>
      <body
        className={`${plusJakartaSans.className} antialiased min-h-screen bg-background text-foreground`}
        suppressHydrationWarning
      >
        <Providers>
          <div className="relative flex min-h-screen flex-col">
            {/* Skip to main content for accessibility */}
            <a
              href="#main-content"
              className="sr-only focus:not-sr-only focus:absolute focus:z-[9999] focus:left-4 focus:top-4 focus:rounded-lg focus:bg-primary focus:px-4 focus:py-2 focus:text-primary-foreground focus:font-medium focus:outline-none focus:ring-2 focus:ring-ring focus:ring-offset-2"
            >
              Skip to main content
            </a>

            {/* Top navigation */}
            <Navbar />

            {/* Page content */}
            <main
              id="main-content"
              className="flex-1"
              role="main"
              tabIndex={-1}
            >
              {children}
            </main>

            {/* Footer */}
            <Footer />
          </div>
        </Providers>
      </body>
    </html>
  )
}