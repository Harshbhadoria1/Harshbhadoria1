<div align="center">

<!-- HERO BANNER -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/hero.svg">
  <img src="assets/hero.svg" alt="Harsh Bhadoria — Data Analyst, ML &amp; Full Stack Developer" width="100%">
</picture>

<br/>

<!-- ANIMATED TYPING SUBTITLE -->
<img src="https://readme-typing-svg.demolab.com/?font=JetBrains+Mono&size=19&duration=3200&pause=800&color=BAE6FD&center=true&vCenter=true&width=950&height=65&repeat=true&lines=Data+Analyst+%E2%80%A2+Machine+Learning+%26+ETL+Pipelines;Medallion+Data+Warehouses+%7C+Star+Schema+%7C+MySQL+%26+PostgreSQL;Python+%E2%80%A2+Pandas+%E2%80%A2+XGBoost+%E2%80%A2+MLflow+%E2%80%A2+Power+BI;ServiceNow+CSA+%E2%80%A2+OCI+2025+Certified+Data+Science;Full+Stack+MERN+Engineering+%E2%80%A2+FastAPI+%E2%80%A2+Docker" alt="Typing Animation" />

<br/>

<!-- QUICK BADGES -->
<p align="center">
  <img src="https://img.shields.io/badge/B.Tech-Computer_Science_%26_Engineering-0284C7?style=for-the-badge&labelColor=0D1526" alt="B.Tech Computer Science &amp; Engineering" />
  <img src="https://img.shields.io/badge/ITM_University_Gwalior-2022--2026-1E3A5F?style=for-the-badge&labelColor=0D1526" alt="ITM University Gwalior" />
  <img src="https://img.shields.io/badge/Location-Gwalior%2C_MP%2C_India-0284C7?style=for-the-badge&labelColor=0D1526" alt="Location" />
</p>

<!-- SOCIAL BADGES -->
<p align="center">
  <a href="https://port-folio-gold-eight-66.vercel.app" target="_blank">
    <img src="https://img.shields.io/badge/Portfolio-Live_Showcase-0EA5E9?style=for-the-badge&logo=vercel&logoColor=F0F7FF&labelColor=0D1526" alt="Portfolio" />
  </a>
  &nbsp;
  <a href="https://www.linkedin.com/in/harsh-bhadoria-a4aa17328/" target="_blank">
    <img src="https://img.shields.io/badge/LinkedIn-Harsh_Bhadoria-0284C7?style=for-the-badge&logo=linkedin&logoColor=F0F7FF" alt="LinkedIn" />
  </a>
  &nbsp;
  <a href="mailto:harshbhadoria6@gmail.com">
    <img src="https://img.shields.io/badge/Email-harshbhadoria6%40gmail.com-1E3A5F?style=for-the-badge&logo=gmail&logoColor=F0F7FF" alt="Email" />
  </a>
  &nbsp;
  <a href="https://github.com/Harshbhadoria1">
    <img src="https://img.shields.io/badge/GitHub-Harshbhadoria1-0D1526?style=for-the-badge&logo=github&logoColor=F0F7FF" alt="GitHub" />
  </a>
</p>

<!-- REAL-TIME TELEMETRY COUNTERS -->
<p align="center">
  <a href="https://github.com/Harshbhadoria1">
    <img src="https://komarev.com/ghpvc/?username=Harshbhadoria1&label=PROFILE+VIEWS&style=for-the-badge&color=0284c7" alt="Profile Views" />
  </a>
  &nbsp;
  <a href="https://github.com/Harshbhadoria1">
    <img src="https://img.shields.io/github/followers/Harshbhadoria1?style=for-the-badge&color=0284C7&labelColor=0D1526&logo=github&label=FOLLOWERS" alt="Followers" />
  </a>
  &nbsp;
  <a href="https://github.com/Harshbhadoria1?tab=repositories">
    <img src="https://img.shields.io/badge/Repositories-Public_Projects-1E3A5F?style=for-the-badge&logo=github&logoColor=F0F7FF" alt="Repositories" />
  </a>
</p>

</div>

---

### <img src="assets/section-about.svg" alt="About Me" width="100%" />

Hi! I'm **Harsh Bhadoria**, a **Data Analyst, Machine Learning & Full Stack Developer** passionate about transforming raw, high-volume datasets into reliable ETL pipelines, predictive models, and actionable business intelligence.

My core engineering focus spans **Python Data Science** (`Pandas`, `NumPy`, `Scikit-learn`, `XGBoost`, `MLflow`), **SQL Data Warehousing** (Medallion Architecture, Star Schema modeling, Data Quality frameworks in `MySQL` & `PostgreSQL`), **BI & Reporting** (`Power BI`, `Excel`), and **Full Stack Web Engineering** (`React.js`, `Node.js`, `FastAPI`).

- **Education**: Pursuing **B.Tech in Computer Science & Engineering** (Aug 2022 – 2026) at **ITM University, Gwalior, MP** (CGPA: 7.10).
- **Data Engineering & BI**: Building idempotent Bronze → Silver → Gold ETL pipelines, metadata-driven Data Quality gates, SCD Types 1 & 2 dimensions, and executive Power BI dashboards.
- **Applied Machine Learning**: Designing modular, schema-validated ML training pipelines with Kolmogorov–Smirnov drift monitoring, `KNNImputer` preprocessing, and MLflow experiment tracking.
- **Location**: Gwalior, Madhya Pradesh, India.

<br/>

**Open To Roles:**
`Data Analyst` • `Data Engineer` • `Machine Learning Engineer` • `Python & Full Stack Developer`

<br/>

---

### <img src="assets/section-projects.svg" alt="Featured Projects" width="100%" />

<table>
<tr>
<td width="50%" valign="top">

### NetShield AI — Phishing Detection
**End-to-End Production ML Pipeline & Experiment Tracking**

> Modular 4-stage ML training pipeline detecting phishing websites and malicious network traffic with automated schema validation, drift detection, and MLflow tracking.

```
[ MongoDB Atlas / CSV ] ──> [ KS Drift & Schema Check ]
                                     │
         ┌───────────────────────────┴───────────────────────┐
         ▼                                                   ▼
[ KNNImputer Transform ]                         [ XGBoost / RF + MLflow ]
(Artifact Versioning)                            (95.8% Acc • 92.6% AUC)
```

- **4-Stage Production Pipeline**: Architected modular `Ingestion → Validation → Transformation → Training` components with custom exception handling and structured logging, cutting debugging time by **40%**.
- **MongoDB Atlas & Drift Gates**: Ingested **10,000+** phishing & network records into MongoDB Atlas (`HarshAI.NetworkData`), validating 31 columns against `schema.yaml` and running `ks_2samp` drift checks.
- **MLflow Experimentation**: Tracked **15+ runs** across Random Forest, XGBoost, Gradient Boosting, and Logistic Regression, hitting **95.8% accuracy**, **93.1% F1**, and **92.6% AUC** (**+12%** over untuned baseline).
- **Containerized Delivery**: Packaged reproducible training artifacts (`preprocessing.pkl`, `model.pkl`) with Docker and GitHub Actions CI checks.

<br/>

<div>
  <img src="https://img.shields.io/badge/Python-1E3A5F?style=flat-square&logo=python&logoColor=BAE6FD" />
  <img src="https://img.shields.io/badge/Scikit--learn-0284C7?style=flat-square&logo=scikitlearn&logoColor=BAE6FD" />
  <img src="https://img.shields.io/badge/XGBoost-1E3A5F?style=flat-square&logo=python&logoColor=BAE6FD" />
  <img src="https://img.shields.io/badge/MLflow-0D1526?style=flat-square&logo=mlflow&logoColor=BAE6FD" />
  <img src="https://img.shields.io/badge/MongoDB_Atlas-0284C7?style=flat-square&logo=mongodb&logoColor=BAE6FD" />
  <img src="https://img.shields.io/badge/Docker-0D1526?style=flat-square&logo=docker&logoColor=BAE6FD" />
</div>

<br/>

**Repository**: [github.com/Harshbhadoria1/Network_Security](https://github.com/Harshbhadoria1/Network_Security)

</td>
<td width="50%" valign="top">

### Olist SQL Data Warehouse
**Medallion Architecture, Data Quality & Star Schema Analytics**

> Production SQL Data Warehouse on the Brazilian Olist E-Commerce dataset featuring idempotent incremental ETL, 40+ automated DQ rules, and sub-second analytical views.

```
[ Olist CSVs ] ──> [ Bronze (Raw) ] ──> [ Silver (DQ + Rejects) ]
                                                  │
                                                  ▼
                 [ 13 Analytical Views ] <── [ Gold Star Schema ]
                 (RFM • Cohort • KPIs)       (SCD Types 1 & 2)
```

- **Idempotent Medallion ETL**: Processed **100,000+ e-commerce transactions** in MySQL 8.0+ using `LOAD DATA INFILE` and hash-based `INSERT ... ON DUPLICATE KEY UPDATE` for **100% pipeline idempotency**.
- **Metadata-Driven Data Quality**: Engineered **40+ automated validation rules** (IQR outlier detection, referential integrity), isolating bad records into **7 dedicated reject tables** at a strict **95% accuracy threshold**.
- **Star Schema & SCD Modeling**: Built conformed dimensions and fact tables using **Slowly Changing Dimensions (SCD Types 1 & 2)** and surrogate keys.
- **Business Intelligence Views**: Delivered sub-second query execution across **13 analytical views**, including **RFM customer segmentation** and **cohort retention models**.

<br/>

<div>
  <img src="https://img.shields.io/badge/MySQL_8.0+-1E3A5F?style=flat-square&logo=mysql&logoColor=BAE6FD" />
  <img src="https://img.shields.io/badge/Medallion_ETL-0284C7?style=flat-square&logo=databricks&logoColor=BAE6FD" />
  <img src="https://img.shields.io/badge/Star_Schema-1E3A5F?style=flat-square&logo=postgresql&logoColor=BAE6FD" />
  <img src="https://img.shields.io/badge/SCD_Type_1_%26_2-0D1526?style=flat-square&logo=mysql&logoColor=BAE6FD" />
  <img src="https://img.shields.io/badge/Data_Quality-0284C7?style=flat-square&logo=checkmarx&logoColor=BAE6FD" />
</div>

<br/>

**Repository**: [github.com/Harshbhadoria1/Olist_datawarehouse](https://github.com/Harshbhadoria1/Olist_datawarehouse)

</td>
</tr>
<tr>
<td width="50%" valign="top">

### Interactive Developer Portfolio
**Liquid Glassmorphism UI, Aurora Canvas & ML Playground**

- Built a responsive portfolio with **React 19, TypeScript, Tailwind CSS, Motion, and Express.js**, featuring a Silk Aurora canvas, interactive ML epoch simulator, playable PySnake arcade, and direct Gmail relay.
- Deployed live on Vercel with a custom LaTeX-styled resume viewer and PDF export.

<div>
  <img src="https://img.shields.io/badge/React_19-1E3A5F?style=flat-square&logo=react&logoColor=BAE6FD" />
  <img src="https://img.shields.io/badge/TypeScript-0284C7?style=flat-square&logo=typescript&logoColor=BAE6FD" />
  <img src="https://img.shields.io/badge/Tailwind_CSS-1E3A5F?style=flat-square&logo=tailwindcss&logoColor=BAE6FD" />
  <img src="https://img.shields.io/badge/Express.js-0D1526?style=flat-square&logo=express&logoColor=BAE6FD" />
</div>

<br/>

**Live**: [port-folio-gold-eight-66.vercel.app](https://port-folio-gold-eight-66.vercel.app) &nbsp;|&nbsp; **Repo**: [PortFolio](https://github.com/Harshbhadoria1/PortFolio)

</td>
<td width="50%" valign="top">

### Planify — Event Management System
**Full Stack MERN Campus & Club Event Platform**

- Developed a full-stack **MERN** web application tailored for college and club event discovery, online registrations, booking management, and an admin control dashboard.
- Engineered RESTful Express endpoints backed by Mongoose schemas for event CRUD, user registration flows, and schedule updates.

<div>
  <img src="https://img.shields.io/badge/MongoDB-1E3A5F?style=flat-square&logo=mongodb&logoColor=BAE6FD" />
  <img src="https://img.shields.io/badge/Express.js-0284C7?style=flat-square&logo=express&logoColor=BAE6FD" />
  <img src="https://img.shields.io/badge/React.js-1E3A5F?style=flat-square&logo=react&logoColor=BAE6FD" />
  <img src="https://img.shields.io/badge/Node.js-0D1526?style=flat-square&logo=nodedotjs&logoColor=BAE6FD" />
</div>

<br/>

**Repository**: [github.com/Harshbhadoria1/planify](https://github.com/Harshbhadoria1/planify)

</td>
</tr>
</table>

<br/>

---

### <img src="assets/section-achievements.svg" alt="Certifications &amp; Credentials" width="100%" />

<table width="100%">
<tr>
  <td width="50%" valign="top">
    <strong>ServiceNow Certified System Administrator (CSA)</strong><br/>
    <sub>Issued by <strong>ServiceNow</strong> — Enterprise ITIL workflows, configuration &amp; platform administration.</sub>
  </td>
  <td width="50%" valign="top">
    <strong>OCI 2025 Certified Data Science Professional</strong><br/>
    <sub>Issued by <strong>Oracle</strong> — End-to-end cloud machine learning, model lifecycle &amp; deployment.</sub>
  </td>
</tr>
<tr>
  <td width="50%" valign="top">
    <strong>MySQL HeatWave Implementation &amp; Analytics</strong><br/>
    <sub>Issued by <strong>Oracle</strong> — High-performance relational querying, indexing &amp; analytical acceleration.</sub>
  </td>
  <td width="50%" valign="top">
    <strong>Machine Learning Certification</strong><br/>
    <sub>Issued by <strong>NPTEL</strong> — Supervised/unsupervised algorithms, optimization &amp; statistical evaluation.</sub>
  </td>
</tr>
</table>

<br/>

---

### <img src="assets/section-skills.svg" alt="Tech Stack" width="100%" />

#### Visual Overview

<p align="left">
  <strong>Languages:</strong><br/>
  <img src="https://skillicons.dev/icons?i=py,cpp,c,js,ts,html,css&theme=dark" alt="Languages" />
</p>

<p align="left">
  <strong>Machine Learning, APIs &amp; Full Stack:</strong><br/>
  <img src="https://skillicons.dev/icons?i=sklearn,fastapi,flask,react,nodejs,express,tailwind&theme=dark" alt="ML and Full Stack" />
</p>

<p align="left">
  <strong>Databases, Cloud &amp; DevOps:</strong><br/>
  <img src="https://skillicons.dev/icons?i=mysql,postgres,mongodb,docker,git,github,vscode&theme=dark" alt="Databases and DevOps" />
</p>

<br/>

#### Detailed Competencies

<table width="100%">
<tr>
  <td width="25%" valign="top"><strong>Languages</strong></td>
  <td>
    <img src="https://img.shields.io/badge/Python-1E3A5F?style=for-the-badge&logo=python&logoColor=BAE6FD" />
    <img src="https://img.shields.io/badge/SQL-0284C7?style=for-the-badge&logo=mysql&logoColor=BAE6FD" />
    <img src="https://img.shields.io/badge/C++-0D1526?style=for-the-badge&logo=cplusplus&logoColor=BAE6FD" />
    <img src="https://img.shields.io/badge/C-1E3A5F?style=for-the-badge&logo=c&logoColor=BAE6FD" />
    <img src="https://img.shields.io/badge/JavaScript_%2F_TS-0284C7?style=for-the-badge&logo=typescript&logoColor=BAE6FD" />
  </td>
</tr>
<tr>
  <td width="25%" valign="top"><strong>Data Analytics &amp; BI</strong></td>
  <td>
    <img src="https://img.shields.io/badge/Pandas-1E3A5F?style=for-the-badge&logo=pandas&logoColor=BAE6FD" />
    <img src="https://img.shields.io/badge/NumPy-0284C7?style=for-the-badge&logo=numpy&logoColor=BAE6FD" />
    <img src="https://img.shields.io/badge/Power_BI-0D1526?style=for-the-badge&logo=powerbi&logoColor=BAE6FD" />
    <img src="https://img.shields.io/badge/Microsoft_Excel-1E3A5F?style=for-the-badge&logo=microsoftexcel&logoColor=BAE6FD" />
    <img src="https://img.shields.io/badge/Matplotlib_%26_Seaborn-0284C7?style=for-the-badge&logo=plotly&logoColor=BAE6FD" />
  </td>
</tr>
<tr>
  <td width="25%" valign="top"><strong>ML, NLP &amp; GenAI</strong></td>
  <td>
    <img src="https://img.shields.io/badge/Scikit--learn-1E3A5F?style=for-the-badge&logo=scikitlearn&logoColor=BAE6FD" />
    <img src="https://img.shields.io/badge/XGBoost-0284C7?style=for-the-badge&logo=python&logoColor=BAE6FD" />
    <img src="https://img.shields.io/badge/MLflow-0D1526?style=for-the-badge&logo=mlflow&logoColor=BAE6FD" />
    <img src="https://img.shields.io/badge/NLP_%26_Deep_Learning-1E3A5F?style=for-the-badge&logo=pytorch&logoColor=BAE6FD" />
    <img src="https://img.shields.io/badge/Generative_AI-0284C7?style=for-the-badge&logo=googlegemini&logoColor=BAE6FD" />
  </td>
</tr>
<tr>
  <td width="25%" valign="top"><strong>Web &amp; API Frameworks</strong></td>
  <td>
    <img src="https://img.shields.io/badge/FastAPI-1E3A5F?style=for-the-badge&logo=fastapi&logoColor=BAE6FD" />
    <img src="https://img.shields.io/badge/Streamlit_%26_Flask-0284C7?style=for-the-badge&logo=streamlit&logoColor=BAE6FD" />
    <img src="https://img.shields.io/badge/React.js-0D1526?style=for-the-badge&logo=react&logoColor=BAE6FD" />
    <img src="https://img.shields.io/badge/Node.js_%26_Express-1E3A5F?style=for-the-badge&logo=nodedotjs&logoColor=BAE6FD" />
    <img src="https://img.shields.io/badge/Tailwind_CSS-0284C7?style=for-the-badge&logo=tailwindcss&logoColor=BAE6FD" />
  </td>
</tr>
<tr>
  <td width="25%" valign="top"><strong>Databases &amp; DevOps</strong></td>
  <td>
    <img src="https://img.shields.io/badge/MySQL_8.0+-1E3A5F?style=for-the-badge&logo=mysql&logoColor=BAE6FD" />
    <img src="https://img.shields.io/badge/PostgreSQL-0284C7?style=for-the-badge&logo=postgresql&logoColor=BAE6FD" />
    <img src="https://img.shields.io/badge/MongoDB_Atlas-0D1526?style=for-the-badge&logo=mongodb&logoColor=BAE6FD" />
    <img src="https://img.shields.io/badge/Docker-1E3A5F?style=for-the-badge&logo=docker&logoColor=BAE6FD" />
    <img src="https://img.shields.io/badge/Git_%26_GitHub-0284C7?style=for-the-badge&logo=github&logoColor=BAE6FD" />
  </td>
</tr>
<tr>
  <td width="25%" valign="top"><strong>Core Fundamentals</strong></td>
  <td>
    <code>Medallion Architecture</code> • <code>Star Schema &amp; SCD Types 1/2</code> • <code>ETL &amp; Data Quality</code> • <code>RFM &amp; Cohort Analysis</code> • <code>Data Structures &amp; Algorithms (C++)</code> • <code>MLOps &amp; Drift Detection</code>
  </td>
</tr>
</table>

<br/>

---

### <img src="assets/section-focus.svg" alt="Current Focus" width="100%" />

```yaml
Building & Engineering:
  - ITSM 360 Analytics Platform: Enterprise ITIL Data Warehouse, XGBoost SLA Breach Predictor & Power BI Suite
  - End-to-End Medallion SQL Data Warehouses with Metadata-Driven Data Quality Gates
  - Reproducible ML Pipelines with MLflow Tracking, Schema Validation & Drift Monitoring

Deepening & Mastering:
  - Advanced SQL Analytics: Window Functions, CTEs, Surrogate Keys & Query Optimization
  - Predictive Modeling: Hyperparameter Tuning, Feature Engineering & Imbalanced Classification
  - Executive BI Storytelling: Interactive Power BI Dashboards & KPI Telemetry

Actively Exploring:
  - Generative AI & RAG Workflows Integrated with Structured Data Pipelines
  - ServiceNow ITIL Operations Bridged with Modern Data Engineering
  - Containerized ML Model Serving via FastAPI & Docker

Open To:
  - Data Analyst & Business Intelligence Roles
  - Data Engineering & ETL Pipeline Roles
  - Machine Learning / Python & Full Stack Developer Opportunities
```

<br/>

---

### <img src="assets/section-activity.svg" alt="GitHub Activity" width="100%" />

<div align="center">

<!-- CONTRIBUTION SNAKE ANIMATION & GENUINE HEATMAP -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Harshbhadoria1/Harshbhadoria1/output/github-snake-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Harshbhadoria1/Harshbhadoria1/output/github-snake.svg">
  <img src="https://ghchart.rshah.org/0EA5E9/Harshbhadoria1" alt="Harsh Bhadoria GitHub Contributions Heatmap" width="100%" />
</picture>

<br/><br/>

<!-- REAL-TIME OBSIDIAN CYAN GITHUB STATISTICS & STREAK -->
<table border="0" align="center">
  <tr>
    <td align="center" valign="middle">
      <img src="https://github-readme-stats.vercel.app/api?username=Harshbhadoria1&show_icons=true&bg_color=060A12&title_color=BAE6FD&text_color=F0F7FF&icon_color=38BDF8&border_color=1E3A5F&include_all_commits=true" alt="Harsh Bhadoria GitHub Stats" height="195" />
    </td>
    <td align="center" valign="middle">
      <img src="https://github-readme-streak-stats.herokuapp.com/?user=Harshbhadoria1&background=060A12&border=1E3A5F&stroke=38BDF8&ring=0284C7&fire=38BDF8&currStreakNum=F0F7FF&sideNums=BAE6FD&currStreakLabel=38BDF8&sideLabels=94A3B8&dates=94A3B8" alt="Harsh Bhadoria Streak Stats" height="195" />
    </td>
  </tr>
  <tr>
    <td colspan="2" align="center" valign="middle">
      <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=Harshbhadoria1&layout=compact&bg_color=060A12&title_color=BAE6FD&text_color=F0F7FF&border_color=1E3A5F" alt="Harsh Bhadoria Top Languages" width="360" />
    </td>
  </tr>
</table>

<p align="center">
  <sub><em>Metrics and contribution telemetry stream live from the GitHub API.</em></sub>
</p>

</div>

<br/>

---

### <img src="assets/section-connect.svg" alt="Connect With Me" width="100%" />

<div align="center">

<!-- CODING & PROFESSIONAL PROFILES -->
<p align="center">
  <a href="https://port-folio-gold-eight-66.vercel.app" target="_blank">
    <img src="https://img.shields.io/badge/Portfolio-Harsh_Bhadoria-0EA5E9?style=for-the-badge&logo=vercel&logoColor=F0F7FF&labelColor=0D1526" alt="Portfolio" />
  </a>
  &nbsp;
  <a href="https://github.com/Harshbhadoria1" target="_blank">
    <img src="https://img.shields.io/badge/GitHub-Harshbhadoria1-0D1526?style=for-the-badge&logo=github&logoColor=F0F7FF" alt="GitHub" />
  </a>
  &nbsp;
  <a href="https://www.linkedin.com/in/harsh-bhadoria-a4aa17328/" target="_blank">
    <img src="https://img.shields.io/badge/LinkedIn-Harsh_Bhadoria-0284C7?style=for-the-badge&logo=linkedin&logoColor=F0F7FF" alt="LinkedIn" />
  </a>
  &nbsp;
  <a href="mailto:harshbhadoria6@gmail.com">
    <img src="https://img.shields.io/badge/Email-harshbhadoria6%40gmail.com-1E3A5F?style=for-the-badge&logo=gmail&logoColor=F0F7FF" alt="Email" />
  </a>
</p>
<br/>

<!-- MINIMAL ANIMATED SVG FOOTER -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/footer.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/footer.svg">
  <img src="assets/footer.svg" alt="Harsh Bhadoria Footer" width="100%">
</picture>

</div>
