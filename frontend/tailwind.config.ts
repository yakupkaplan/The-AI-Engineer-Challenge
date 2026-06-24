import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./src/pages/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/components/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/app/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  theme: {
    extend: {
      colors: {
        sage: {
          50: "#f4f7f4",
          100: "#e8f0e8",
          200: "#c8dcc8",
          300: "#a0c3a0",
          400: "#72a372",
          500: "#4d864d",
          600: "#3a6e3a",
          700: "#2f592f",
          800: "#274727",
          900: "#1f371f",
        },
      },
    },
  },
  plugins: [],
};

export default config;
