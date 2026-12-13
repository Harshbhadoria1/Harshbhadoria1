<div align="center">

<!-- CINEMATIC OBSIDIAN AURORA HERO COCKPIT -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/hero.svg">
  <img src="assets/hero.svg" alt="Harsh Bhadoria — Data Analyst, ML &amp; ETL Systems Engineer, Full Stack Developer" width="100%">
</picture>

<br/>

<!-- ANIMATED TYPING TELEMETRY -->
<img src="https://readme-typing-svg.demolab.com/?font=JetBrains+Mono&size=18&duration=3000&pause=800&color=22D3EE&center=true&vCenter=true&width=950&height=54&repeat=true&lines=Data+Analyst+%E2%80%A2+ETL+%26+Medallion+Data+Warehouses;95.8%25+Accuracy+ML+Pipelines+%7C+XGBoost+%E2%80%A2+MLflow+%E2%80%A2+KS+Drift+Checks;100K%2B+Rows+Star+Schema+%7C+40%2B+Data+Quality+Rules+%7C+SCD+Types+1+%26+2;ServiceNow+CSA+%E2%80%A2+OCI+2025+Data+Science+%E2%80%A2+MySQL+HeatWave;Python+%E2%80%A2+SQL+%E2%80%A2+Power+BI+%E2%80%A2+FastAPI+%E2%80%A2+React+%26+Node.js" alt="Typing Animation" />

<br/>

<!-- ACTION & UPLINK BAR -->
<p align="center">
  <a href="https://port-folio-gold-eight-66.vercel.app" target="_blank">
    <img src="https://img.shields.io/badge/Portfolio-Live_App-22D3EE?style=for-the-badge&logo=vercel&logoColor=05070E&labelColor=0B1120" alt="Live Portfolio" />
  </a>
  &nbsp;
  <a href="https://www.linkedin.com/in/harsh-bhadoria-a4aa17328/" target="_blank">
    <img src="https://img.shields.io/badge/LinkedIn-Connect-8B5CF6?style=for-the-badge&logo=linkedin&logoColor=F8FAFC&labelColor=0B1120" alt="LinkedIn" />
  </a>
  &nbsp;
  <a href="mailto:harshbhadoria6@gmail.com">
    <img src="https://img.shields.io/badge/Email-harshbhadoria6%40gmail.com-34D399?style=for-the-badge&logo=gmail&logoColor=05070E&labelColor=0B1120" alt="Email" />
  </a>
  &nbsp;
  <a href="https://komarev.com/ghpvc/?username=Harshbhadoria1">
    <img src="https://komarev.com/ghpvc/?username=Harshbhadoria1&label=VIEWS&style=for-the-badge&color=0284c7" alt="Profile Views" />
  </a>
  &nbsp;
  <a href="https://github.com/Harshbhadoria1">
    <img src="https://img.shields.io/github/followers/Harshbhadoria1?style=for-the-badge&color=8B5CF6&labelColor=0B1120&logo=github&label=FOLLOWERS" alt="Followers" />
  </a>
</p>

</div>

<br/>

<!-- 01 // PROFILE & ENGINEERING DNA -->
<img src="assets/section-about.svg" alt="About Me &amp; Engineering DNA" width="100%" />

<br/>

> **Computer Science undergraduate at ITM University, Gwalior** specializing in **Data Analytics, SQL Data Warehousing, and Production Machine Learning**, paired with **Full Stack MERN** engineering. I turn messy, large-scale datasets into idempotent ETL pipelines, validated ML models, and decision-ready BI intelligence.

<br/>

<div align="center">
  <img src="assets/dna-card.svg" alt="Engineering DNA &amp; Identity Spec Telemetry" width="100%" />
</div>

<br/>

<!-- 02 // FEATURED PRODUCTION SYSTEMS -->
<img src="assets/section-projects.svg" alt="Featured Production Systems" width="100%" />

<br/>

<table>
<tr>
<td width="50%" valign="top">

### NetShield AI — Phishing Detection
**End-to-End Production ML Pipeline &amp; Experiment Tracking**

<img src="assets/arch-netshield.svg" alt="NetShield AI 4-Stage ML Pipeline" width="100%" />

<br/><br/>

- **Modular 4-Stage Pipeline**: Architected `Ingestion → Validation → Transformation → Training` with custom exception handling and structured logging, cutting debugging time by **40%**.
- **Schema &amp; Drift Gates**: Ingested **10,000+** phishing/network records in **MongoDB Atlas** (`HarshAI.NetworkData`), validating **31 columns** via `schema.yaml` and running `ks_2samp` drift checks.
- **MLflow Optimization**: Tracked **15+ runs** across XGBoost, Random Forest, Gradient Boosting &amp; Logistic Regression — achieving **95.8% accuracy**, **93.1% F1**, and **92.6% AUC** (**+12%** over baseline).
- **Reproducible Packaging**: Exported `preprocessing.pkl` &amp; `model.pkl` inside Docker with GitHub Actions CI.

<br/>

<p>
  <img src="https://img.shields.io/badge/Python-0F172A?style=flat-square&logo=python&logoColor=22D3EE" />
  <img src="https://img.shields.io/badge/Scikit--learn-0F172A?style=flat-square&logo=scikitlearn&logoColor=A78BFA" />
  <img src="https://img.shields.io/badge/XGBoost-0F172A?style=flat-square&logo=python&logoColor=34D399" />
  <img src="https://img.shields.io/badge/MLflow-0F172A?style=flat-square&logo=mlflow&logoColor=22D3EE" />
  <img src="https://img.shields.io/badge/MongoDB_Atlas-0F172A?style=flat-square&logo=mongodb&logoColor=34D399" />
  <img src="https://img.shields.io/badge/Docker-0F172A?style=flat-square&logo=docker&logoColor=38BDF8" />
</p>

**[Explore Repository → Network_Security](https://github.com/Harshbhadoria1/Network_Security)**

</td>
<td width="50%" valign="top">

### Olist SQL Data Warehouse
**Medallion Architecture, Data Quality &amp; Star Schema**

<img src="assets/arch-olist.svg" alt="Olist SQL Medallion Architecture" width="100%" />

<br/><br/>

- **Idempotent Medallion ETL**: Processed **100,000+ e-commerce transactions** in **MySQL 8.0+** using `LOAD DATA INFILE` and hash-based `INSERT ... ON DUPLICATE KEY UPDATE` for **100% pipeline idempotency**.
- **Metadata-Driven Data Quality**: Enforced **40+ automated validation rules** (IQR outlier detection, referential integrity), isolating bad records into **7 dedicated reject tables** at a **95%+ accuracy threshold**.
- **Star Schema &amp; SCD Modeling**: Designed conformed dimensions and fact tables using **Slowly Changing Dimensions (SCD Types 1 &amp; 2)** and surrogate keys.
- **Sub-Second BI Views**: Delivered **13 analytical views** powering **RFM segmentation** and **cohort retention models**.

<br/>

<p>
  <img src="https://img.shields.io/badge/MySQL_8.0+-0F172A?style=flat-square&logo=mysql&logoColor=22D3EE" />
  <img src="https://img.shields.io/badge/Medallion_ETL-0F172A?style=flat-square&logo=databricks&logoColor=FBBF24" />
  <img src="https://img.shields.io/badge/Star_Schema-0F172A?style=flat-square&logo=postgresql&logoColor=A78BFA" />
  <img src="https://img.shields.io/badge/SCD_1_%26_2-0F172A?style=flat-square&logo=mysql&logoColor=34D399" />
  <img src="https://img.shields.io/badge/DQ_Framework-0F172A?style=flat-square&logo=checkmarx&logoColor=22D3EE" />
</p>

**[Explore Repository → Olist_datawarehouse](https://github.com/Harshbhadoria1/Olist_datawarehouse)**

</td>
</tr>
<tr>
<td width="50%" valign="top">

### Interactive Developer Portfolio
**Liquid Glassmorphism UI · Aurora Canvas · ML Sandbox**

- Built with **React 19, TypeScript, Tailwind CSS, Motion, and Express.js**, featuring an interactive Neural Constellation canvas, ML Epoch simulator, playable PySnake arcade, and Express-to-Gmail relay.
- Live on Vercel with an integrated LaTeX-styled resume viewer and PDF download.

<p>
  <img src="https://img.shields.io/badge/React_19-0F172A?style=flat-square&logo=react&logoColor=22D3EE" />
  <img src="https://img.shields.io/badge/TypeScript-0F172A?style=flat-square&logo=typescript&logoColor=38BDF8" />
  <img src="https://img.shields.io/badge/Tailwind_CSS-0F172A?style=flat-square&logo=tailwindcss&logoColor=22D3EE" />
  <img src="https://img.shields.io/badge/Express.js-0F172A?style=flat-square&logo=express&logoColor=A78BFA" />
</p>

**[Live Demo → port-folio-gold-eight-66.vercel.app](https://port-folio-gold-eight-66.vercel.app)** &nbsp;|&nbsp; **[Source → PortFolio](https://github.com/Harshbhadoria1/PortFolio)**

</td>
<td width="50%" valign="top">

### Planify — Event Management System
**Full Stack MERN Campus &amp; Club Event Platform**

- Full-stack **MERN** web application built for college and club event discovery, online bookings, attendee management, and an administrative control panel.
- Implemented RESTful Express APIs with Mongoose data modeling for event lifecycle CRUD and booking workflows.

<p>
  <img src="https://img.shields.io/badge/MongoDB-0F172A?style=flat-square&logo=mongodb&logoColor=34D399" />
  <img src="https://img.shields.io/badge/Express.js-0F172A?style=flat-square&logo=express&logoColor=A78BFA" />
  <img src="https://img.shields.io/badge/React.js-0F172A?style=flat-square&logo=react&logoColor=22D3EE" />
  <img src="https://img.shields.io/badge/Node.js-0F172A?style=flat-square&logo=nodedotjs&logoColor=34D399" />
</p>

**[Explore Repository → planify](https://github.com/Harshbhadoria1/planify)**

</td>
</tr>
</table>

<br/>

<!-- 03 // CERTIFICATIONS & CREDENTIALS -->
<img src="assets/section-achievements.svg" alt="Certifications &amp; Industry Credentials" width="100%" />

<br/>

<div align="center">
  <img src="assets/certs-wall.svg" alt="Verified Industry Certifications Wall" width="100%" />
</div>

<br/>

<!-- 04 // TECHNICAL ARSENAL -->
<img src="assets/section-skills.svg" alt="Technical Arsenal" width="100%" />

<br/>

<div align="center">

<p>
  <img src="https://skillicons.dev/icons?i=py,cpp,c,js,ts,html,css&theme=dark" alt="Languages" />
  &nbsp;&nbsp;
  <img src="https://skillicons.dev/icons?i=sklearn,fastapi,flask,react,nodejs,express,tailwind&theme=dark" alt="ML &amp; Web" />
  &nbsp;&nbsp;
  <img src="https://skillicons.dev/icons?i=mysql,postgres,mongodb,docker,git,github,vscode&theme=dark" alt="Data &amp; DevOps" />
</p>

</div>

<br/>

<table width="100%">
<tr>
  <td width="24%" valign="top"><strong>Languages &amp; Query</strong></td>
  <td>
    <img src="https://img.shields.io/badge/Python-0F172A?style=for-the-badge&logo=python&logoColor=22D3EE" />
    <img src="https://img.shields.io/badge/SQL-0F172A?style=for-the-badge&logo=mysql&logoColor=38BDF8" />
    <img src="https://img.shields.io/badge/C++-0F172A?style=for-the-badge&logo=cplusplus&logoColor=A78BFA" />
    <img src="https://img.shields.io/badge/C-0F172A?style=for-the-badge&logo=c&logoColor=94A3B8" />
    <img src="https://img.shields.io/badge/TypeScript_%2F_JS-0F172A?style=for-the-badge&logo=typescript&logoColor=22D3EE" />
  </td>
</tr>
<tr>
  <td width="24%" valign="top"><strong>Analytics &amp; BI</strong></td>
  <td>
    <img src="https://img.shields.io/badge/Pandas-0F172A?style=for-the-badge&logo=pandas&logoColor=22D3EE" />
    <img src="https://img.shields.io/badge/NumPy-0F172A?style=for-the-badge&logo=numpy&logoColor=38BDF8" />
    <img src="https://img.shields.io/badge/Power_BI-0F172A?style=for-the-badge&logo=powerbi&logoColor=FBBF24" />
    <img src="https://img.shields.io/badge/Microsoft_Excel-0F172A?style=for-the-badge&logo=microsoftexcel&logoColor=34D399" />
    <img src="https://img.shields.io/badge/Matplotlib_%26_Seaborn-0F172A?style=for-the-badge&logo=plotly&logoColor=A78BFA" />
  </td>
</tr>
<tr>
  <td width="24%" valign="top"><strong>ML, NLP &amp; MLOps</strong></td>
  <td>
    <img src="https://img.shields.io/badge/Scikit--learn-0F172A?style=for-the-badge&logo=scikitlearn&logoColor=FBBF24" />
    <img src="https://img.shields.io/badge/XGBoost-0F172A?style=for-the-badge&logo=python&logoColor=34D399" />
    <img src="https://img.shields.io/badge/MLflow-0F172A?style=for-the-badge&logo=mlflow&logoColor=22D3EE" />
    <img src="https://img.shields.io/badge/NLP_%26_Deep_Learning-0F172A?style=for-the-badge&logo=pytorch&logoColor=A78BFA" />
    <img src="https://img.shields.io/badge/Generative_AI-0F172A?style=for-the-badge&logo=googlegemini&logoColor=22D3EE" />
  </td>
</tr>
<tr>
  <td width="24%" valign="top"><strong>Full Stack &amp; Data</strong></td>
  <td>
    <img src="https://img.shields.io/badge/FastAPI-0F172A?style=for-the-badge&logo=fastapi&logoColor=34D399" />
    <img src="https://img.shields.io/badge/Streamlit_%26_Flask-0F172A?style=for-the-badge&logo=streamlit&logoColor=22D3EE" />
    <img src="https://img.shields.io/badge/React_%26_Node.js-0F172A?style=for-the-badge&logo=react&logoColor=22D3EE" />
    <img src="https://img.shields.io/badge/MySQL_%26_PostgreSQL-0F172A?style=for-the-badge&logo=postgresql&logoColor=38BDF8" />
    <img src="https://img.shields.io/badge/MongoDB_%26_Docker-0F172A?style=for-the-badge&logo=docker&logoColor=22D3EE" />
  </td>
</tr>
</table>

<br/>

<!-- 05 // ROADMAP -->
<img src="assets/section-focus.svg" alt="Current Engineering Focus" width="100%" />

<br/>

```yaml
In Active Development:
  - ITSM 360 Analytics Platform: Enterprise ITIL Data Warehouse, XGBoost SLA Breach Predictor & Power BI Suite
  - Bridging ServiceNow CSA Operations with Automated Medallion Data Engineering

Core Engineering Craft:
  - Idempotent SQL ETL Pipelines, 40+ Rule Data Quality Frameworks & SCD Type 1/2 Star Schemas
  - Reproducible ML Pipelines with MLflow Experiment Tracking & Kolmogorov-Smirnov Drift Detection
  - Executive Power BI Dashboards, RFM Customer Segmentation & Cohort Retention Analytics

Open To Opportunities:
  - Data Analyst • Business Intelligence Analyst
  - Data Engineer • Analytics Engineer
  - Machine Learning / Python & Full Stack Developer
```

<br/>

<!-- 06 // LIVE GITHUB TELEMETRY -->
<img src="assets/section-activity.svg" alt="Live GitHub Telemetry &amp; Activity" width="100%" />

<br/>

<div align="center">

<!-- CONTRIBUTION SNAKE ANIMATION & FALLBACK HEATMAP -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Harshbhadoria1/Harshbhadoria1/output/github-snake-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Harshbhadoria1/Harshbhadoria1/output/github-snake.svg">
  <img src="https://ghchart.rshah.org/22D3EE/Harshbhadoria1" alt="Harsh Bhadoria Contribution Snake" width="100%" />
</picture>

<br/><br/>

<!-- SELF-GENERATED LIVE TELEMETRY + STREAK CARDS -->
<table border="0" align="center">
  <tr>
    <td align="center" valign="middle">
      <img src="https://raw.githubusercontent.com/Harshbhadoria1/Harshbhadoria1/output/github-stats.svg" alt="Harsh Bhadoria GitHub Telemetry" width="430" />
    </td>
    <td align="center" valign="middle">
      <img src="https://raw.githubusercontent.com/Harshbhadoria1/Harshbhadoria1/output/top-langs.svg" alt="Harsh Bhadoria Top Languages" width="430" />
    </td>
  </tr>
  <tr>
    <td colspan="2" align="center" valign="middle">
      <img src="https://streak-stats.demolab.com/?user=Harshbhadoria1&background=05070E&border=1E293B&stroke=22D3EE&ring=8B5CF6&fire=34D399&currStreakNum=F8FAFC&sideNums=BAE6FD&currStreakLabel=22D3EE&sideLabels=94A3B8&dates=64748B" alt="Harsh Bhadoria Contribution Streak" height="180" />
    </td>
  </tr>
</table>

<p align="center">
  <sub><em>Telemetry cards &amp; contribution snake auto-sync every 12 hours directly via GitHub Actions.</em></sub>
</p>

</div>

<br/>

<!-- 07 // UPLINK & FOOTER -->
<img src="assets/section-connect.svg" alt="Connect &amp; Collaborate" width="100%" />

<br/>

<div align="center">

<p align="center">
  <a href="https://port-folio-gold-eight-66.vercel.app" target="_blank">
    <img src="https://img.shields.io/badge/Portfolio-Live_Website-22D3EE?style=for-the-badge&logo=vercel&logoColor=05070E&labelColor=0B1120" alt="Portfolio" />
  </a>
  &nbsp;
  <a href="https://github.com/Harshbhadoria1" target="_blank">
    <img src="https://img.shields.io/badge/GitHub-Harshbhadoria1-F8FAFC?style=for-the-badge&logo=github&logoColor=F8FAFC&labelColor=0B1120" alt="GitHub" />
  </a>
  &nbsp;
  <a href="https://www.linkedin.com/in/harsh-bhadoria-a4aa17328/" target="_blank">
    <img src="https://img.shields.io/badge/LinkedIn-Harsh_Bhadoria-8B5CF6?style=for-the-badge&logo=linkedin&logoColor=F8FAFC&labelColor=0B1120" alt="LinkedIn" />
  </a>
  &nbsp;
  <a href="mailto:harshbhadoria6@gmail.com">
    <img src="https://img.shields.io/badge/Email-harshbhadoria6%40gmail.com-34D399?style=for-the-badge&logo=gmail&logoColor=05070E&labelColor=0B1120" alt="Email" />
  </a>
</p>

<br/>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/footer.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/footer.svg">
  <img src="assets/footer.svg" alt="Harsh Bhadoria Footer" width="100%">
</picture>

</div>
