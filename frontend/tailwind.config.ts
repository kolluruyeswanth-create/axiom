import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./app/**/*.{js,ts,jsx,tsx,mdx}",
    "./components/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  theme: {
    extend: {
      colors: {
        brand: {
          ink: "#13212b",
          slate: "#355468",
          mist: "#d7e2ea",
          sand: "#f3efe5",
          accent: "#c46a2b",
        },
      },
    },
  },
  plugins: [],
};

export default config;
