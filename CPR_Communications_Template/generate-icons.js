const sharp = require('sharp');
const fs = require('fs');

// Create a simple icon using Sharp
async function generateIcons() {
  const iconSvg = `
    <svg width="512" height="512" viewBox="0 0 512 512" xmlns="http://www.w3.org/2000/svg">
      <rect width="512" height="512" fill="#1976d2" rx="64"/>
      <circle cx="256" cy="160" r="20" fill="#fff"/>
      <rect x="100" y="220" width="312" height="20" fill="#fff" rx="10"/>
      <rect x="100" y="270" width="312" height="20" fill="#fff" rx="10"/>
      <rect x="100" y="320" width="220" height="20" fill="#fff" rx="10"/>
      <rect x="100" y="370" width="260" height="20" fill="#fff" rx="10"/>
      <path d="M256 120 L276 140 L256 160 L236 140 Z" fill="#ffc107"/>
    </svg>
  `;

  // Generate 512x512 icon
  await sharp(Buffer.from(iconSvg))
    .png()
    .resize(512, 512)
    .toFile('./public/icon-512x512.png');

  // Generate 192x192 icon
  await sharp(Buffer.from(iconSvg))
    .png()
    .resize(192, 192)
    .toFile('./public/icon-192x192.png');

  // Generate 180x180 Apple touch icon
  await sharp(Buffer.from(iconSvg))
    .png()
    .resize(180, 180)
    .toFile('./public/apple-touch-icon.png');

  console.log('Icons generated successfully!');
}

generateIcons().catch(console.error);
