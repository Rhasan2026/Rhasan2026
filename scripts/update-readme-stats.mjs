import { readFileSync, writeFileSync } from "node:fs";

const USERNAME = process.env.STATS_USERNAME ?? "Rhasan2026";
const PATH = "README.md";

const inner = [
  '<div align="center">',
  `  <img src="https://img.shields.io/github/followers/${USERNAME}?style=for-the-badge&logo=github&label=Followers&color=58A6FF" alt="Followers" />`,
  `  <img src="https://img.shields.io/github/stars/${USERNAME}?style=for-the-badge&logo=github&label=Total%20Stars&color=6E7681" alt="Stars" />`,
  `  <img src="https://img.shields.io/github/commit-activity/t/${USERNAME}?style=for-the-badge&logo=git&label=Commits%2FWeek&color=3FB950" alt="Commits/Week" />`,
  `  <img src="https://img.shields.io/github/repo-size/${USERNAME}/${USERNAME}?style=for-the-badge&logo=github&label=Repo%20Size&color=21262D" alt="Repo Size" />`,
  '  <img src="assets/top-languages.svg" alt="Core Stack" />',
  "</div>",
].join("\n");

let md = readFileSync(PATH, "utf8");
const re = /<!-- STATS:START -->[\s\S]*?<!-- STATS:END -->/;
if (!re.test(md)) {
  console.error("STATS markers not found");
  process.exit(1);
}
md = md.replace(re, `<!-- STATS:START -->\n${inner}\n<!-- STATS:END -->`);
writeFileSync(PATH, md);
console.log("README STATS block refreshed");
