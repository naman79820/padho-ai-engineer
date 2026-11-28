# About Naman Chhabra

## In one line
Full-stack and backend engineer, Google Summer of Code 2026 contributor at CircuitVerse, #1 ranked community contributor there, SDE Intern at Simplify Medtech, and builder of BreakIn, an AI assistant that helps people get jobs at startups.

## Quick facts
- **Name:** Naman Chhabra
- **Based in:** Delhi NCR, India
- **Education:** B.Tech in Computer Science & Engineering, JIMS Engineering Management Technical Campus (2023 – 2027)
- **Schooling:** Intermediate (PCM with Computer Science), Gandhi Memorial School, 2023
- **Currently:** SDE Intern at Simplify Medtech (Apr 2026 – Present), open-source maintainer at CircuitVerse, and building BreakIn (breakin.live)
- **Core stack:** Ruby on Rails, Node.js, Angular, React, Go, Python, PostgreSQL, Redis, Kafka, Docker, AWS
- **Focus areas:** backend systems, distributed systems, and AI agents

---

## My journey

### 1. Getting started: learning by rebuilding things I used (2023)
I started coding seriously when I joined my B.Tech in Computer Science in 2023. Like a lot of people, I learned the web by rebuilding products I used every day. My early GitHub is full of them: a Netflix clone, a Spotify clone in HTML, CSS and JavaScript, a Twitter clone with TailwindCSS, and several website clones.

They weren't perfect (my Netflix clone wasn't even responsive), but rebuilding real products taught me how layouts, components and user flows actually fit together. It also taught me the habit I still rely on: the fastest way to understand something is to build it.

### 2. Going full-stack: from pages to products
Once the frontend felt comfortable, I wanted to know what happens after you click a button. I moved into the backend: building APIs with Node.js and Express, then NestJS, adding authentication with JWT, and connecting everything to real databases. I learned React and Angular for the frontend, deployed projects on Netlify, Vercel and AWS, and slowly went from building pages to building complete products.

Along the way I picked up Java, C and C++ for computer-science fundamentals, and later Go and Ruby. I don't stick to one language; I pick what the problem needs and learn it properly.

### 3. Open source: CircuitVerse (Aug 2025 – Present)
The biggest turning point was open source. In August 2025 I made my first contribution to CircuitVerse, an open-source platform for designing and simulating digital circuits, used by 300k+ students and educators.

What started as one pull request became a real commitment:
- **100+ pull requests authored, 55+ merged into production**
- **70+ pull requests reviewed** across six repositories
- **Ranked #1 community contributor**
- **Migrated the admin panel to Avo Admin**
- **Built the Community Leaderboard** (circuitverse-leaderboard, my most-forked repository with 59 forks, because other contributors build on it)
- **Became sole maintainer** of a repository

Open source changed how I write software. I learned to read large unfamiliar codebases, write code other people have to maintain, take review feedback without ego, and give clear, kind reviews to others. Working in public, I also learned that communication matters as much as code. On GitHub I've earned the Pull Shark (x3), Pair Extraordinaire (x2), Quickdraw and YOLO achievements.

### 4. Google Summer of Code 2026 (May 2026 – Aug 2026)
My open-source work led to being selected for Google Summer of Code 2026 with CircuitVerse. My project was a **multi-tenant Organizations module**, built end to end in Ruby on Rails:
- Designed the PostgreSQL schema for organizations and members
- Implemented **role-based access control** with Pundit
- Redesigned the member-management UI with AJAX
- Built organization dashboards and routing with ViewComponents and Stimulus
- Added **email-based member invitations**
- Wrote **30+ RSpec unit and integration tests**

GSoC was my first time owning a large feature from design to production on my own schedule, with mentors reviewing my work. It taught me to plan, break work into milestones, and communicate progress clearly.

### 5. Industry experience: Simplify Medtech (Apr 2026 – Present)
In April 2026 I joined Simplify Medtech Private Limited (SimplifyMVT) as an SDE Intern, working on healthcare software used by hospital clients. Here I learned what production means when real customers depend on it:
- Built, tested, debugged and deployed full-stack features with **Angular, Node.js and TailwindCSS**
- Designed and maintained **RESTful APIs and third-party integrations**, cutting **API response time by 30%**
- Led implementation and configuration for hospital clients, improving **onboarding turnaround by 40%**
- Supported system monitoring, information security, backup and disaster-recovery operations
- Wrote technical documentation and coordinated directly with customers and partners

### 6. Going deeper: distributed systems
To understand how systems behave at scale, I built a **Distributed Task Scheduler** with a microservices architecture in **Go, Kafka and Redis**, using a priority-based PostgreSQL job queue with delayed execution, retries and fault tolerance. I deployed it on **AWS EC2 with Docker Compose and NGINX**, and added **Prometheus, Grafana and Elasticsearch** for real-time monitoring, alerting and performance metrics.

### 7. AI engineering: building with LLMs and agents
Most recently I've been going deep into AI engineering, and not just calling APIs: building agent systems properly, with evaluation, observability and safety.

My main project here is **PR Sentinel**, a multi-agent GitHub pull request reviewer built with **LangGraph**:
- A planner routes changed files to **three parallel LLM reviewers** (security, logic, tests), and an aggregator merges their findings into a draft review
- A **human-in-the-loop approval gate** using LangGraph interrupts and a SQLite checkpointer, so paused runs survive restarts
- A custom **MCP server** exposing 6 GitHub tools, which refuses to post without an HMAC-signed, PR-scoped approval token
- A **FastAPI** webhook service with signature verification, **Prometheus/Grafana** metrics and **Langfuse** tracing
- A labelled **eval suite** that exposed a diff-anchoring bug; the fix raised **recall from 0.55 to 0.67**, backed by **500+ pytest tests**

I also build smaller AI tools to learn: resume parsers with structured output, a resume-to-job-description matcher, and this chatbot you're talking to right now.

### 8. Building BreakIn (breakin.live)
Today I'm building **BreakIn**, an AI assistant that helps people break into startups with proof of their work. It finds startups that just raised, launched or are hiring and match your background, drafts emails to founders based on your real work (sent only after you approve), handles follow-ups, helps you reply, and runs interview prep, including AI video interviews. It's in beta, opening to small groups from a waitlist, starting in India.

BreakIn brings together everything I've learned: full-stack product building, integrations, AI agents, and a lot of thought about privacy. It only reads founder replies to emails it sent, and nothing goes out without the user tapping Send.

---

## What drives me
- **Building things people actually use.** From CircuitVerse's 300k+ users to hospital clients to BreakIn's users, I care most about work that leaves the screen and helps someone.
- **Understanding things from the inside.** I learn best by building: clones when I started, a distributed scheduler to understand queues, an agent system to understand LLMs.
- **Ownership.** I like being the person who is responsible for something end to end, from the first design to fixing it in production.
- **Consistency.** I treat coding and the gym the same way: steady progress every day beats occasional bursts.

## What I'm looking for
- **Roles:** Backend or Full-stack Software Engineer (SDE-1 or internship); also excited by AI-engineering roles
- **Interested in:** distributed systems, backend infrastructure, developer tools, fintech or healthcare systems, and AI agents / LLM-powered products
- **Environment:** product-focused teams that ship often, own their systems in production, and take code review and testing seriously
- **Growth:** working with strong senior engineers, owning features early, and growing into designing systems at scale

## Strengths (with proof)
- **Ownership:** Sole maintainer of a CircuitVerse repository; owned the GSoC Organizations module end to end; building BreakIn myself.
- **Shipping to production:** 55+ PRs merged into a platform with 300k+ users; features deployed to hospital clients at Simplify Medtech.
- **Measurable impact:** 30% faster API responses and 40% faster client onboarding at Simplify Medtech.
- **Quality and testing:** 30+ RSpec tests in GSoC; 500+ pytest tests and a labelled eval suite in PR Sentinel.
- **Collaboration:** 70+ PR reviews for other contributors; direct coordination with hospital customers and partners; technical documentation.
- **Range:** Production work in Ruby on Rails, Angular, Node.js and Go, plus AI systems in Python with LangGraph, FastAPI and MCP.
- **Learning speed:** Went from HTML/CSS clones in 2023 to GSoC, an industry internship and production AI agents by 2026.

## How I work
- I break big features into small, reviewable pull requests.
- I write tests as part of the feature, not after it.
- I measure before and after optimising, so I can prove the impact.
- I read the existing code before changing it, and I respect the conventions already there.
- I ask clear questions early rather than ship the wrong thing.
- I document what I build so the next person doesn't have to guess.

## Achievements
- Google Summer of Code 2026 contributor (CircuitVerse)
- Ranked #1 community contributor at CircuitVerse
- 100+ open-source pull requests, 55+ merged to production, 70+ reviewed
- Sole maintainer of a CircuitVerse repository
- Built the CircuitVerse Community Leaderboard (59 forks)
- GitHub achievements: Pull Shark (x3), Pair Extraordinaire (x2), Quickdraw, YOLO
- Building BreakIn, an AI product now in beta

## Timeline
| When | What |
|---|---|
| 2023 | Finished Intermediate (PCM with CS), Gandhi Memorial School; started B.Tech CSE at JIMS |
| 2023 – 2024 | Learned web development by rebuilding Netflix, Spotify and Twitter; moved into full-stack with Node.js, Express, React |
| Aug 2025 | First contribution to CircuitVerse; went on to 100+ PRs and the #1 contributor rank |
| Apr 2026 | Joined Simplify Medtech as SDE Intern |
| May – Aug 2026 | Google Summer of Code 2026 at CircuitVerse: Organizations module |
| 2026 | Built PR Sentinel and the Distributed Task Scheduler; started building BreakIn |
| 2027 | Graduating with B.Tech in CSE |

## Availability
- **Graduating:** 2027
- **Currently:** SDE Intern at Simplify Medtech
- **Open to:** internships now, and full-time roles from graduation
- **Location:** based in Delhi NCR; open to discussing remote, hybrid or relocation

## Outside work
- **Gym and lifting:** I spend a lot of my free time either coding or lifting. Training taught me discipline and patience, and that small daily progress compounds.
- **Open-source community:** helping new contributors get started and reviewing their PRs.
- **Exploring new tech:** AI agents and LLM tooling, and I've explored Web3 and how blockchain connects with real-world apps.
- **Happy to talk about:** tech in general, building products, and the gym.

## Contact
- Email: naman79820@gmail.com
- GitHub: https://github.com/naman79820
- LinkedIn: https://www.linkedin.com/in/naman79820/
- BreakIn: https://breakin.live

## Ask me directly
If asked about any of these, politely ask the recruiter to contact me by email:
- Salary expectations or current compensation
- Notice period and exact joining date
- Personal or family details
- Details about BreakIn's business, users or funding
- Anything not covered in this file or my resume