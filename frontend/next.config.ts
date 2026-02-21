import type { NextConfig } from 'next';

const nextConfig: NextConfig = {
  output: 'standalone',
  
  images: {
    remotePatterns: [
      {
        protocol: 'https',
        hostname: 'picsum.photos',
        pathname: '/**',
      },
      {
        protocol: 'http',
        hostname: 'api.localhost',
        pathname: '/**',
      },
      {
        protocol: 'https',
        hostname: 'api.yachtrental.com',
        pathname: '/**',
      },
      {
        protocol: 'https',
        hostname: 'api.yachtrental.local',
        pathname: '/**',
      },
    ],
    formats: ['image/avif', 'image/webp'],
  },

  typescript: {
    tsconfigPath: './tsconfig.json',
  },

  experimental: {
    optimizePackageImports: ['@radix-ui/react-icons'],
  },

  env: {
    NEXT_PUBLIC_API_URL: process.env.NEXT_PUBLIC_API_URL || 'http://api.localhost:8000',
  },
};

export default nextConfig;