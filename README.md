<!-- ============================================================
     SEO / STRUCTURED DATA
     Machine-readable metadata for search engines and AI crawlers.
     Keep the JSON-LD valid JSON; validate edits before committing.
     ============================================================ -->
<div>
  <!-- General meta -->
  <meta name="description" content="Rakibul Hasan (Rhasan@dev) - Senior Full Stack Developer. Next.js, TypeScript, Supabase, Prisma, AI/LLM and RAG systems. Open to remote full-stack and AI/LLM roles in 2027." />
  <meta name="keywords" content="Rakibul Hasan, Rhasan@dev, Full Stack Developer, Next.js, TypeScript, Supabase, Prisma, PostgreSQL, FastAPI, AI, LLM, RAG, pgvector, remote developer, 2027, Open to Work" />
  <meta name="author" content="Rakibul Hasan" />
  <meta name="robots" content="index, follow, max-image-preview:large" />

  <!-- Open Graph -->
  <meta property="og:type" content="profile" />
  <meta property="og:site_name" content="Rhasan@dev" />
  <meta property="og:locale" content="en_US" />
  <meta property="og:title" content="Rakibul Hasan (Rhasan@dev) - Senior Full Stack Developer" />
  <meta property="og:description" content="Full-stack developer open to remote roles in 2027. Next.js, TypeScript, Supabase, AI/LLM, RAG." />
  <meta property="og:url" content="https://github.com/Rhasan2026" />
  <meta property="og:image" content="https://github.com/Rhasan2026.png" />
  <meta property="og:image:alt" content="Rakibul Hasan (Rhasan@dev), Senior Full Stack Developer" />

  <!-- Twitter / X card -->
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="Rakibul Hasan (Rhasan@dev) - Senior Full Stack Developer" />
  <meta name="twitter:description" content="Full-stack developer open to remote roles in 2027. Next.js, TypeScript, Supabase, AI/LLM, RAG." />
  <meta name="twitter:image" content="https://github.com/Rhasan2026.png" />

  <link rel="canonical" href="https://github.com/Rhasan2026" />

  <!-- JSON-LD: Person schema for rich results and AI answer engines -->
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "Person",
    "@id": "https://github.com/Rhasan2026#person",
    "name": "Rakibul Hasan",
    "alternateName": "Rhasan@dev",
    "url": "https://github.com/Rhasan2026",
    "image": {
      "@type": "ImageObject",
      "url": "https://github.com/Rhasan2026.png",
      "caption": "Rakibul Hasan (Rhasan@dev)"
    },
    "description": "Senior Full Stack Developer and AI builder specializing in Next.js, TypeScript, FastAPI, Supabase, Prisma, PostgreSQL with pgvector, RAG and AI/LLM systems. Open to remote full-stack and AI/LLM roles in 2027.",
    "jobTitle": "Senior Full Stack Developer",
    "worksFor": {
      "@type": "Organization",
      "name": "Independent",
      "legalName": "Freelance",
      "description": "Self-employed full-stack and AI developer"
    },
    "knowsAbout": [
      "Next.js",
      "TypeScript",
      "React",
      "Node.js",
      "FastAPI",
      "Supabase",
      "Prisma",
      "PostgreSQL",
      "pgvector",
      "Docker",
      "CI/CD",
      "AI/LLM",
      "RAG",
      "Full Stack Development"
    ],
    "knowsLanguage": [
      "English",
      "Bengali",
      "Hindi"
    ],
    "email": "rbkhan00009@gmail.com",
    "telephone": "+8801774471120",
    "homeLocation": {
      "@type": "Place",
      "name": "Remote worldwide",
      "address": {
        "@type": "PostalAddress",
        "addressLocality": "Remote",
        "addressCountry": "Worldwide"
      }
    },
    "sameAs": [
      "https://github.com/Rhasan2026",
      "https://www.linkedin.com/in/rakibul-hasan-khan-uiu/",
      "https://twitter.com/Rakibulhas35269",
      "https://rhasan-dev-bd-com.vercel.app/"
    ]
  }
  </script>
</div>

<div align="center">

  <!-- TUI terminal hero -->
  <img src="assets/header.svg" alt="Rakibul Hasan, Rhasan@dev, Full-Stack Developer" width="100%" />

  <br/>

  <img src="https://img.shields.io/badge/STATUS-OPEN%20TO%20WORK-00FFAA?style=for-the-badge&logo=checkmarx&logoColor=white" alt="Open to work" />
  <img src="https://img.shields.io/badge/Remote-Worldwide-2088FF?style=for-the-badge" alt="Remote worldwide" />
  <img src="https://img.shields.io/badge/2027-REMOTE%20READY-FF00AA?style=for-the-badge" alt="2027 remote ready" />

</div>

<br/>

---

<br/>

## Hi, I'm Rakibul Hasan (Rhasan@dev)

<div align="center">
  <img src="https://readme-typing-svg.herokuapp.com?font=Fira+Code&pause=1000&color=00FFAA&background=0D1117&center=true&vCenter=true&width=640&lines=Rhasan@dev+%7C+Full-Stack+Developer;Next.js%2C+TypeScript%2C+FastAPI%2C+Supabase;RAG+%26+pgvector+AI%2FLLM+Systems;Open+to+Remote+Roles+in+2027" alt="Typing SVG" />
</div>

<br/>

<table>
  <tr>
    <td width="60%" valign="top">

**Senior Full Stack Developer** Next.js, TypeScript, Supabase, Prisma. I build production-grade web apps from secure databases to polished UIs, with hands-on AI/LLM integration through RAG and pgvector. I work remote, WFH, and freelance, and I'm open to remote full-stack and AI/LLM roles in 2027.

- BSc in Computer Science and Engineering, United International University, enrolled 2027
- Focus: Next.js 15, TypeScript, Node.js, FastAPI, PostgreSQL, Docker, CI/CD
- Currently: OllamoMUI, a local LLM proxy with 26 models, RAG, memory, and a dashboard
- Looking for: remote full-stack and AI/LLM roles in 2027
- 20+ production-ready applications shipped

    </td>
    <td width="40%" align="center">

<img src="assets/github-stats.svg" alt="GitHub Stats" width="100%" />

    </td>
  </tr>
</table>

<br/>

---

<br/>

## System Architecture

```mermaid
flowchart TD
    Client[Client Browser] -->|HTTPS| Edge[Vercel Edge Network]
    Edge -->|Next.js 15 App Router| UI[React UI Layer]
    UI -->|Server Actions| API[FastAPI Backend]
    API -->|SQL| DB[(PostgreSQL + Prisma)]
    DB -->|pgvector| Vector[Vector Search]
    API -->|RAG Pipeline| LLM[LLM Gateway 26 Models]
    LLM -->|Memory| Cache[(Supabase Cache)]
    UI -->|Auth| Auth[Supabase Auth]
    API -->|CI/CD| Deploy[GitHub Actions Deploy]

    style Client fill:#0D1117,stroke:#00FFAA,stroke-width:2px
    style UI fill:#141417,stroke:#00D4FF,stroke-width:2px
    style API fill:#141417,stroke:#3178C6,stroke-width:2px
    style DB fill:#141417,stroke:#4169E1,stroke-width:2px
    style LLM fill:#141417,stroke:#FF00AA,stroke-width:2px
```

<br/>

---

<br/>

## Tech Stack Graph

```mermaid
graph LR
    subgraph Frontend[Frontend]
        N1[Next.js 15]:::premium
        N2[React]:::premium
        N3[TypeScript]:::premium
        N4[Tailwind CSS]:::premium
    end

    subgraph Backend[Backend]
        B1[FastAPI]:::premium
        B2[Node.js]:::premium
        B3[Supabase]:::premium
    end

    subgraph Data[Data & AI]
        D1[PostgreSQL]:::premium
        D2[Prisma ORM]:::premium
        D3[pgvector]:::premium
        D4[RAG Pipeline]:::premium
        D5[26 LLM Models]:::premium
    end

    subgraph DevOps[DevOps]
        O1[Docker]:::premium
        O2[GitHub Actions]:::premium
        O3[Linux]:::premium
    end

    N1 --- N2
    N1 --- N3
    N1 --- N4
    B1 --- B2
    B1 --- B3
    D1 --- D2
    D1 --- D3
    D3 --- D4
    D4 --- D5
    O1 --- O2
    O2 --- O3

    classDef premium fill:#0D1117,stroke:#00FFAA,stroke-width:2px,color:#fff;
```

<br/>

---

<br/>

## Career Timeline

```mermaid
timeline
    title Career Journey
    section Freelance
        Apr 2023 - Present : Independent Full Stack and AI Developer
        : 20+ production apps, 26+ AI models, Vercel + Linux
    section CODERSOFT
        Apr 2023 - Mar 2024 : Full-stack Developer
        : Next.js, Python FastAPI, database optimization, secure APIs
    section ClippingBD
        13 Oct 2025 - 30 Mar 2026 : Developer
        : Data analysis, full-stack dev, CI/CD pipelines, code reviews
    section Education
        2027 : BSc Computer Science and Engineering
        : United International University
```

<br/>

---

<br/>

## Project Relationship Graph

```mermaid
graph TB
    P1[OllamoMUI]:::project
    P2[Portfolio]:::project
    P3[GradBridge]:::project

    P1 -->|Local LLM Proxy| A1[26 Models]
    P1 -->|RAG + Memory| A2[Dashboard]
    P1 -->|Deploy| A3[Vercel]

    P2 -->|Next.js + React| B1[TypeScript]
    P2 -->|PostgreSQL + Prisma| B2[ORM]
    P2 -->|Deploy| B3[Vercel]

    P3 -->|AI Agent Workspace| C1[RAG Chat]
    P3 -->|Diff Approval| C2[File Editing]
    P3 -->|Deploy| C3[Vercel]

    A1 -.->|Shared| B1
    C1 -.->|Shared| A2

    classDef project fill:#141417,stroke:#00FFAA,stroke-width:2px,color:#fff;
```

<br/>

---

<br/>

## What I Build

<div align="center">

<table>
  <tr>
    <td align="center" width="33%">
      <img src="https://img.shields.io/badge/Web%20Apps-Next.js%2015-000000?style=for-the-badge&logo=nextdotjs&logoColor=white" width="100%" />
      <br/><br/>
      Server-side rendered, App Router, production-grade full-stack applications on Vercel.
    </td>
    <td align="center" width="33%">
      <img src="https://img.shields.io/badge/API%20Layer-FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" width="100%" />
      <br/><br/>
      High-performance Python APIs, secure endpoints, and database-driven services.
    </td>
    <td align="center" width="33%">
      <img src="https://img.shields.io/badge/Data-PostgreSQL%20%2B%20Prisma-4169E1?style=for-the-badge&logo=postgresql&logoColor=white" width="100%" />
      <br/><br/>
      Relational data modeling, type-safe queries, pgvector for AI vector search.
    </td>
  </tr>
  <tr>
    <td align="center" width="33%">
      <img src="https://img.shields.io/badge/AI-LLM-RAG%20%2B%20pgvector-FF00AA?style=for-the-badge" width="100%" />
      <br/><br/>
      Local LLM proxies, RAG pipelines, memory, and model gateways with 26+ providers.
    </td>
    <td align="center" width="33%">
      <img src="https://img.shields.io/badge/DevOps-Docker%20%2B%20CI%2FCD-2496ED?style=for-the-badge&logo=docker&logoColor=white" width="100%" />
      <br/><br/>
      Containerized deployment, automated pipelines, and self-managed Linux hosting.
    </td>
    <td align="center" width="33%">
      <img src="https://img.shields.io/badge/Desktop-PySide6-00FFAA?style=for-the-badge" width="100%" />
      <br/><br/>
      Cross-platform desktop applications with Python and Qt.
    </td>
  </tr>
</table>

</div>

<br/>

---

<br/>

## Stack

<div align="center">

![Next.js 15](https://img.shields.io/badge/Next.js%2015-000000?style=for-the-badge&logo=nextdotjs&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-339933?style=for-the-badge&logo=nodedotjs&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Supabase](https://img.shields.io/badge/Supabase-3FCF8E?style=for-the-badge&logo=supabase&logoColor=white)

![Prisma](https://img.shields.io/badge/Prisma-2D3748?style=for-the-badge&logo=prisma&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![pgvector](https://img.shields.io/badge/pgvector-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![CI/CD](https://img.shields.io/badge/CI%2FCD-00FFAA?style=for-the-badge&logo=githubactions&logoColor=white)

![React](https://img.shields.io/badge/React-61DAFB?style=for-the-badge&logo=react&logoColor=black)
![Tailwind](https://img.shields.io/badge/Tailwind-06B6D4?style=for-the-badge&logo=tailwindcss&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)

</div>

<br/>

---

<br/>

## Experience

### Developer, ClippingBD
**13 Oct, 2025 - 30 Mar, 2026**

- Worked with data analysis tools, front-end full-stack development, Python and FastAPI, and technical support engineering
- Designed application modules, ran code reviews, mentored juniors, and managed CI/CD deployment pipelines

### Developer, CODERSOFT
**Apr, 2023 - Mar, 2024**

- Full-stack development with Next.js and Python FastAPI, modular system architecture, database query optimization, and secure API engineering
- Built full-stack solutions, optimized database queries for enterprise data handling, integrated third-party platforms, and debugged structured code

### Independent Full Stack and AI Developer, Freelance
**Apr, 2023 - Present**

- Web and desktop application delivery with Next.js, FastAPI, and PySide6, AI gateway and RAG workspace development with pgvector, and Google Colab model training pipelines
- Delivered 20+ production-grade web and desktop apps on Vercel and self-managed Linux, integrated 26+ AI models including DeepSeek, OpenAI, Gemini, and Groq

<br/>

---

<br/>

## Education

- **Bachelor of Science (BSc), Computer Science and Engineering**, United International University, enrolled 2027

<br/>

---

<br/>

## Featured Projects

<table>
  <tr>
    <td align="center" width="33%">
      <img src="https://img.shields.io/badge/OllamoMUI-Local%20LLM%20Proxy-00FFAA?style=for-the-badge" width="100%" />
      <br/><br/>
      Local LLM proxy for 26 free models with RAG, memory, and a dashboard.
      <br/><br/>
      [![Live](https://img.shields.io/badge/Live-Site-00FFAA?style=flat-square)](https://ollamomui.vercel.app/)
    </td>
    <td align="center" width="33%">
      <img src="https://img.shields.io/badge/Portfolio-Full%20Stack-00FFAA?style=for-the-badge" width="100%" />
      <br/><br/>
      Next.js, React, TypeScript, PostgreSQL, Prisma, Vercel developer portfolio.
      <br/><br/>
      [![Live](https://img.shields.io/badge/Live-Site-00FFAA?style=flat-square)](https://rhasan-dev-bd-com.vercel.app/)
    </td>
    <td align="center" width="33%">
      <img src="https://img.shields.io/badge/GradBridge-AI%20Agent%20Workspace-00FFAA?style=for-the-badge" width="100%" />
      <br/><br/>
      Multi-user AI agent workspace with RAG chat and diff-approved file editing.
      <br/><br/>
      [![Live](https://img.shields.io/badge/Live-Site-00FFAA?style=flat-square)](https://grad-bridge-beta.vercel.app/)
    </td>
  </tr>
</table>

<div align="center">

[![GitHub Profile](https://img.shields.io/badge/GitHub-Rhasan2026-181717?style=for-the-badge&logo=github)](https://github.com/Rhasan2026)

</div>

<br/>

---

<br/>

## Languages

<table>
  <tr>
    <td align="center">Language</td>
    <td align="center">Reading</td>
    <td align="center">Writing</td>
    <td align="center">Speaking</td>
  </tr>
  <tr>
    <td align="center">English</td>
    <td align="center">High</td>
    <td align="center">High</td>
    <td align="center">Medium</td>
  </tr>
  <tr>
    <td align="center">Bengali</td>
    <td align="center">High</td>
    <td align="center">High</td>
    <td align="center">High</td>
  </tr>
  <tr>
    <td align="center">Hindi</td>
    <td align="center">Low</td>
    <td align="center">Low</td>
    <td align="center">High</td>
  </tr>
</table>

<br/>

---

<br/>

## Skills & Activity

<!-- STATS:START -->
<div align="center">
  <img src="https://img.shields.io/github/followers/Rhasan2026?style=for-the-badge&logo=github&label=Followers&color=00FFAA" alt="Followers" />
  <img src="https://img.shields.io/github/stars/Rhasan2026?style=for-the-badge&logo=github&label=Total%20Stars&color=FFD700" alt="Stars" />
  <img src="https://img.shields.io/github/commit-activity/t/Rhasan2026?style=for-the-badge&logo=git&label=Commits%2FWeek&color=2088FF" alt="Commits/Week" />
  <img src="https://img.shields.io/github/repo-size/Rhasan2026/Rhasan2026?style=for-the-badge&logo=github&label=Repo%20Size&color=FF00AA" alt="Repo Size" />
  <img src="https://github-readme-streak-stats.herokuapp.com/?user=Rhasan2026&theme=dark&hide_border=true&background=0D1117&stroke=00FFAA&ring=00FFAA&fire=FF00AA&currStreakNum=00FFAA&sideNums=00FFAA&dates=8b949e" alt="Streak Stats" />
  <img src="assets/top-languages.svg" alt="Top Languages" />
</div>
<!-- STATS:END -->

<br/>

### Contribution Snake

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/snake-dark.svg" />
    <img src="assets/snake.svg" alt="Contribution Snake" width="100%" />
  </picture>
</div>

<br/>

---

<br/>

## Contact

<div align="center">

[![Portfolio](https://img.shields.io/badge/Portfolio-000000?logo=google-chrome&logoColor=white&style=for-the-badge)](https://rhasan-dev-bd-com.vercel.app/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?logo=linkedin&logoColor=white&style=for-the-badge)](https://www.linkedin.com/in/rakibul-hasan-khan-uiu/)
[![X (Twitter)](https://img.shields.io/badge/X-000000?logo=x&logoColor=white&style=for-the-badge)](https://twitter.com/Rakibulhas35269)
[![Gmail](https://img.shields.io/badge/Gmail-D14836?logo=gmail&logoColor=white&style=for-the-badge)](mailto:rbkhan00009@gmail.com)
[![Phone](https://img.shields.io/badge/Phone-%2B8801774471120-25D366?style=for-the-badge&logo=whatsapp&logoColor=white)](tel:+8801774471120)

</div>

<br/>

---

<br/>

<img src="assets/footer.svg" alt="Rakibul Hasan, Rhasan@dev" width="100%" />
