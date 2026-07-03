/** @type {import('next').NextConfig} */
const nextConfig = {
  output: "standalone",
  images: { domains: [process.env.NEXT_PUBLIC_S3_DOMAIN || ""] },
};
module.exports = nextConfig;
