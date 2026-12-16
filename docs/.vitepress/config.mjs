import json5 from "json5";
import fs from "fs";
import { fileURLToPath, URL } from "node:url";
import { defineConfig } from "vitepress";

// Sidebars are authored as JSON5 (comments allowed) next to the content.
// Paths resolve relative to this config file (docs/.vitepress/ -> docs/).
const readSidebar = (p) =>
  json5.parse(fs.readFileSync(new URL(`../${p}`, import.meta.url), "utf8"));

const hrFunctionalEN = readSidebar("hr/functional/v2/sidebar.json5");
const hrFunctionalID = readSidebar("hr-id/functional/v2/sidebar.json5");
const hrTechnical = readSidebar("hr/technical/v2.0/sidebar.json5");

// Deployment guides are flat markdown files — sidebar built inline.
const deploymentSidebar = [
  {
    text: "Deployment",
    collapsed: false,
    items: [
      { text: "Overview", link: "/deployment/overview" },
      { text: "Prerequisites", link: "/deployment/prerequisites" },
      { text: "Quick Start", link: "/deployment/quickstart" },
      { text: "Production", link: "/deployment/production" },
      { text: "Nginx & SSL", link: "/deployment/nginx-ssl" },
      { text: "Backup & Restore", link: "/deployment/database-backup" },
      { text: "Upgrading", link: "/deployment/upgrading" },
      { text: "Security", link: "/deployment/security" },
      { text: "Troubleshooting", link: "/deployment/troubleshooting" },
      { text: "Windows", link: "/deployment/windows" },
      { text: "License Activation", link: "/deployment/license" },
    ],
  },
];

export default defineConfig({
  // Served under /docs/ by Django (docs_view) in app deployments; the
  // standalone docs compose service keeps base "/". DOCS_BASE env selects.
  base: process.env.DOCS_BASE || "/",
  title: "MAX HRMS Docs",
  description: "Documentation for MAX HRMS — HRMS server + user guide (English & Bahasa Indonesia)",
  cleanUrls: true,
  lastUpdated: true,
  ignoreDeadLinks: [/^https?:\/\/localhost/],

  head: [
    ["link", { rel: "icon", type: "image/png", href: "%BASE_URL%logo.png" }],
    ["meta", { name: "theme-color", content: "#4f46e5" }],
  ],

  vite: {
    resolve: {
      alias: [
        {
          find: /^.*\/VPNavBar\.vue$/,
          replacement: fileURLToPath(
            new URL("./theme/components/NavLayout.vue", import.meta.url)
          ),
        },
        {
          find: /^.*\/VPNavBarMenu\.vue$/,
          replacement: fileURLToPath(
            new URL("./theme/components/VPNavBarMenu.vue", import.meta.url)
          ),
        },
        {
          find: /^.*\/VPCarbonAds\.vue$/,
          replacement: fileURLToPath(
            new URL("./theme/components/VPCarbonAds.vue", import.meta.url)
          ),
        },
      ],
    },
  },

  themeConfig: {
    search: {
      provider: "local",
      options: {
        translations: {
          button: { buttonText: "Search documentation…", buttonAriaLabel: "Search documentation" },
        },
      },
    },
    logo: {
      light: "/logo.png",
      dark: "/logo-dark.png",
    },
    siteTitle: "MAX HRMS Docs",
    nav: [
      { text: "Home", link: "/" },
      {
        text: "Docs",
        items: [
          { text: "User Guide (EN)", link: "/hr/functional/v2/" },
          { text: "Panduan Pengguna (ID)", link: "/hr-id/functional/v2/" },
          { text: "Technical", link: "/hr/technical/v2.0/" },
          { text: "Deployment", link: "/deployment/overview" },
        ],
      },
      {
        text: "GitHub",
        link: "https://github.com/bryankldr/maxhrms",
      },
    ],
    sidebar: {
      "/hr/functional/v2/": hrFunctionalEN,
      "/hr-id/functional/v2/": hrFunctionalID,
      "/hr/technical/v2.0/": hrTechnical,
      "/deployment/": deploymentSidebar,
    },
    socialLinks: [
      { icon: "github", link: "https://github.com/bryankldr/maxhrms" },
    ],
    footer: {
      message: "Released under the LGPL-2.1 License.",
      copyright: "Copyright © MAX HRMS — derived from Horilla HRMS.",
    },
  },
});
