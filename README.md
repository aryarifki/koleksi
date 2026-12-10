# Koleksi Skills Agen AI (350+ Specialized Skills)

<p align="center">
  <img src="https://img.shields.io/badge/Stack-Python-1E293B?style=flat-square&logo=python&logoColor=white" alt="Primary Stack: Python" />
</p>

Repositori ini berisi kurasi dan koleksi lengkap **350 skill spesialis** untuk agen AI (Google Antigravity, OpenCode, Claude Code, dan AI Coding Agents lainnya). Seluruh skill telah dikelompokkan secara terstruktur ke dalam 7 kategori utama agar mudah dicari, dipelajari, dan digunakan sesuai kebutuhan.

---

## Table of Contents

- [Ringkasan Kategori](#ringkasan-kategori)
- [Cara Menggunakan Skill di AI Agent](#cara-menggunakan-skill-di-ai-agent)
- [Indeks Lengkap Seluruh Skill (350 Skills)](#indeks-lengkap-seluruh-skill-350-skills)

## Ringkasan Kategori

| Folder Kategori | Nama Kategori | Jumlah Skill | Fokus Utama |
| :--- | :--- | :---: | :--- |
| [`01-cloud-infrastructure-google`](./01-cloud-infrastructure-google) | Cloud Infrastructure & Google Cloud | 146 | GKE, Compute, BigQuery, Spanner, Storage, IAM, Networking, Cloud Run |
| [`02-ai-and-machine-learning`](./02-ai-and-machine-learning) | Artificial Intelligence & Machine Learning | 39 | Vertex AI, Agent Platform, Gemini APIs, Genkit SDK, RAG, Fine-tuning |
| [`03-security-and-penetration-testing`](./03-security-and-penetration-testing) | Security, Pentest & SecOps | 33 | Reconnaissance, Exploitation, Web App Pentest, SecOps, Code Audit |
| [`04-software-engineering-and-development`](./04-software-engineering-and-development) | Software Engineering & Database Architecture | 22 | Python, SQL, PostgreSQL, Rust Migration, API Design, Testing & Architecture |
| [`05-devops-cicd-and-sre`](./05-devops-cicd-and-sre) | DevOps, CI/CD, SRE & Reverse Engineering | 15 | CI/CD Pipelines, SRE Monitoring, Reverse Engineering (REA), Git Tooling |
| [`06-product-management-and-strategy`](./06-product-management-and-strategy) | Product Management, UX & Business Strategy | 70 | Frameworks (Ansoff, Lean, SWOT), Customer Discovery, Metrics, PRD |
| [`07-antigravity-and-agent-frameworks`](./07-antigravity-and-agent-frameworks) | Antigravity, Swarms & Orchestration | 25 | Antigravity Customizations, Swarm Coordination, Meta-Navigators |
| **TOTAL** | **Koleksi Lengkap** | **350 Skills** | **Multi-domain Production Ready** |

---

## Cara Menggunakan Skill di AI Agent

### 1. Di Google Antigravity
Tempatkan folder skill yang diinginkan ke dalam direktori skill Antigravity:
```bash
cp -r <nama-kategori>/<nama-skill> ~/.agents/skills/
```

### 2. Di OpenCode
Tambahkan folder skill ke konfigurasi `opencode.json` atau letakkan di direktori skills:
```bash
cp -r <nama-kategori>/<nama-skill> ~/.config/opencode/skills/
```

### 3. Panggilan On-Demand (Hemat Token)
Gunakan pola *On-Demand Router* (`skills-navigator`): simpan seluruh koleksi ini di sistem lokal (misal `/root/.skills-library/`), lalu biarkan agen membaca `SKILL.md` yang relevan secara mandiri hanya saat tugas tersebut dieksekusi.

---

## Indeks Lengkap Seluruh Skill (350 Skills)

### [Cloud Infrastructure & Google Cloud](./01-cloud-infrastructure-google) (146 skills)

| No | Nama Skill | Deskripsi |
| :---: | :--- | :--- |
| 1 | [alloydb-basics](./01-cloud-infrastructure-google/alloydb-basics/SKILL.md) | >- |
| 2 | [api-gateway-backend-security-and-rate-limiting](./01-cloud-infrastructure-google/api-gateway-backend-security-and-rate-limiting/SKILL.md) | >- |
| 3 | [api-gateway-mcp-server](./01-cloud-infrastructure-google/api-gateway-mcp-server/SKILL.md) | >- |
| 4 | [api-gateway-openapi-spec-authoring](./01-cloud-infrastructure-google/api-gateway-openapi-spec-authoring/SKILL.md) | >- |
| 5 | [api-gateway-troubleshooting](./01-cloud-infrastructure-google/api-gateway-troubleshooting/SKILL.md) | >- |
| 6 | [apigee-agent-gateway-governance](./01-cloud-infrastructure-google/apigee-agent-gateway-governance/SKILL.md) | >- |
| 7 | [application-design-center-design-deploy](./01-cloud-infrastructure-google/application-design-center-design-deploy/SKILL.md) | >- |
| 8 | [application-integration-authoring](./01-cloud-infrastructure-google/application-integration-authoring/SKILL.md) | >- |
| 9 | [application-integration-basics](./01-cloud-infrastructure-google/application-integration-basics/SKILL.md) | >- |
| 10 | [application-integration-troubleshooting](./01-cloud-infrastructure-google/application-integration-troubleshooting/SKILL.md) | >- |
| 11 | [assured-workloads-basics](./01-cloud-infrastructure-google/assured-workloads-basics/SKILL.md) | >- |
| 12 | [assuredworkloads-environment-assessor](./01-cloud-infrastructure-google/assuredworkloads-environment-assessor/SKILL.md) | >- |
| 13 | [assuredworkloads-frameworks-author](./01-cloud-infrastructure-google/assuredworkloads-frameworks-author/SKILL.md) | >- |
| 14 | [assuredworkloads-frameworks-navigator](./01-cloud-infrastructure-google/assuredworkloads-frameworks-navigator/SKILL.md) | >- |
| 15 | [bigquery-basics](./01-cloud-infrastructure-google/bigquery-basics/SKILL.md) | >- |
| 16 | [bigquery-bigframes](./01-cloud-infrastructure-google/bigquery-bigframes/SKILL.md) | >- |
| 17 | [bigquery-migration-data-exporter](./01-cloud-infrastructure-google/bigquery-migration-data-exporter/SKILL.md) | >- |
| 18 | [bigquery-migration-data-loader](./01-cloud-infrastructure-google/bigquery-migration-data-loader/SKILL.md) | >- |
| 19 | [bigquery-migration-metadata-extractor](./01-cloud-infrastructure-google/bigquery-migration-metadata-extractor/SKILL.md) | >- |
| 20 | [bigquery-migration-sql-translator](./01-cloud-infrastructure-google/bigquery-migration-sql-translator/SKILL.md) | >- |
| 21 | [bigquery-migration-validator](./01-cloud-infrastructure-google/bigquery-migration-validator/SKILL.md) | >- |
| 22 | [bigquery-observability](./01-cloud-infrastructure-google/bigquery-observability/SKILL.md) | >- |
| 23 | [bigquery-optimization](./01-cloud-infrastructure-google/bigquery-optimization/SKILL.md) | >- |
| 24 | [bigquery-troubleshooting](./01-cloud-infrastructure-google/bigquery-troubleshooting/SKILL.md) | >- |
| 25 | [bigquery-udfs](./01-cloud-infrastructure-google/bigquery-udfs/SKILL.md) | >- |
| 26 | [bigtable-basics](./01-cloud-infrastructure-google/bigtable-basics/SKILL.md) | >- |
| 27 | [cloud-armor-crs-rule-upgrader](./01-cloud-infrastructure-google/cloud-armor-crs-rule-upgrader/SKILL.md) | >- |
| 28 | [cloud-build-basics](./01-cloud-infrastructure-google/cloud-build-basics/SKILL.md) | >- |
| 29 | [cloud-databases-onboarding](./01-cloud-infrastructure-google/cloud-databases-onboarding/SKILL.md) | >- |
| 30 | [cloud-logging-configuration-basics](./01-cloud-infrastructure-google/cloud-logging-configuration-basics/SKILL.md) | >- |
| 31 | [cloud-logging-cross-project-configuration](./01-cloud-infrastructure-google/cloud-logging-cross-project-configuration/SKILL.md) | >- |
| 32 | [cloud-logging-finops](./01-cloud-infrastructure-google/cloud-logging-finops/SKILL.md) | >- |
| 33 | [cloud-logging-query-generation](./01-cloud-infrastructure-google/cloud-logging-query-generation/SKILL.md) | >- |
| 34 | [cloud-monitoring-alert-configuration](./01-cloud-infrastructure-google/cloud-monitoring-alert-configuration/SKILL.md) | >- |
| 35 | [cloud-monitoring-chart-generation](./01-cloud-infrastructure-google/cloud-monitoring-chart-generation/SKILL.md) | >- |
| 36 | [cloud-monitoring-list-time-series-request](./01-cloud-infrastructure-google/cloud-monitoring-list-time-series-request/SKILL.md) | >- |
| 37 | [cloud-monitoring-metric-selection](./01-cloud-infrastructure-google/cloud-monitoring-metric-selection/SKILL.md) | >- |
| 38 | [cloud-monitoring-notification-channels-configuration](./01-cloud-infrastructure-google/cloud-monitoring-notification-channels-configuration/SKILL.md) | >- |
| 39 | [cloud-monitoring-promql-query](./01-cloud-infrastructure-google/cloud-monitoring-promql-query/SKILL.md) | >- |
| 40 | [cloud-network-insights](./01-cloud-infrastructure-google/cloud-network-insights/SKILL.md) | >- |
| 41 | [cloud-operator](./01-cloud-infrastructure-google/cloud-operator/SKILL.md) | >- |
| 42 | [cloud-operator-setup](./01-cloud-infrastructure-google/cloud-operator-setup/SKILL.md) | >- |
| 43 | [cloud-operator-share-context](./01-cloud-infrastructure-google/cloud-operator-share-context/SKILL.md) | >- |
| 44 | [cloud-run-alert-configuration](./01-cloud-infrastructure-google/cloud-run-alert-configuration/SKILL.md) | >- |
| 45 | [cloud-run-basics](./01-cloud-infrastructure-google/cloud-run-basics/SKILL.md) | >- |
| 46 | [cloud-sql-basics](./01-cloud-infrastructure-google/cloud-sql-basics/SKILL.md) | >- |
| 47 | [cloud-trace-querying](./01-cloud-infrastructure-google/cloud-trace-querying/SKILL.md) | >- |
| 48 | [compute-future-reservations](./01-cloud-infrastructure-google/compute-future-reservations/SKILL.md) | >- |
| 49 | [compute-host-events-troubleshooting](./01-cloud-infrastructure-google/compute-host-events-troubleshooting/SKILL.md) | >- |
| 50 | [compute-mig-autoscaling-troubleshooting](./01-cloud-infrastructure-google/compute-mig-autoscaling-troubleshooting/SKILL.md) | >- |
| 51 | [compute-on-demand-reservations](./01-cloud-infrastructure-google/compute-on-demand-reservations/SKILL.md) | >- |
| 52 | [compute-resource-availability-troubleshooting](./01-cloud-infrastructure-google/compute-resource-availability-troubleshooting/SKILL.md) | >- |
| 53 | [compute-spot-capacity-advice](./01-cloud-infrastructure-google/compute-spot-capacity-advice/SKILL.md) | >- |
| 54 | [compute-vm-creation](./01-cloud-infrastructure-google/compute-vm-creation/SKILL.md) | >- |
| 55 | [datalineage-bigquery-asset-impact-analysis](./01-cloud-infrastructure-google/datalineage-bigquery-asset-impact-analysis/SKILL.md) | >- |
| 56 | [datalineage-summary](./01-cloud-infrastructure-google/datalineage-summary/SKILL.md) | >- |
| 57 | [developer-device-platform-basics](./01-cloud-infrastructure-google/developer-device-platform-basics/SKILL.md) | >- |
| 58 | [developer-device-platform-device-run](./01-cloud-infrastructure-google/developer-device-platform-device-run/SKILL.md) | >- |
| 59 | [firebase-basics](./01-cloud-infrastructure-google/firebase-basics/SKILL.md) | >- |
| 60 | [gcloud](./01-cloud-infrastructure-google/gcloud/SKILL.md) | >- |
| 61 | [gke-ai-troubleshooting-handle-disruption-gpu-tpu](./01-cloud-infrastructure-google/gke-ai-troubleshooting-handle-disruption-gpu-tpu/SKILL.md) | >- |
| 62 | [gke-ai-troubleshooting-jobset-interruption](./01-cloud-infrastructure-google/gke-ai-troubleshooting-jobset-interruption/SKILL.md) | >- |
| 63 | [gke-ai-troubleshooting-node-unresponsive-timeout](./01-cloud-infrastructure-google/gke-ai-troubleshooting-node-unresponsive-timeout/SKILL.md) | >- |
| 64 | [gke-ai-troubleshooting-tpu-dynamic-slices-monitoring](./01-cloud-infrastructure-google/gke-ai-troubleshooting-tpu-dynamic-slices-monitoring/SKILL.md) | >- |
| 65 | [gke-ai-troubleshooting-tpu-metrics-monitoring](./01-cloud-infrastructure-google/gke-ai-troubleshooting-tpu-metrics-monitoring/SKILL.md) | >- |
| 66 | [gke-ai-troubleshooting-tpu-mxla-hang](./01-cloud-infrastructure-google/gke-ai-troubleshooting-tpu-mxla-hang/SKILL.md) | >- |
| 67 | [gke-ai-troubleshooting-tpu-partition-overlap](./01-cloud-infrastructure-google/gke-ai-troubleshooting-tpu-partition-overlap/SKILL.md) | >- |
| 68 | [gke-ai-troubleshooting-tpu-performance-degradation](./01-cloud-infrastructure-google/gke-ai-troubleshooting-tpu-performance-degradation/SKILL.md) | >- |
| 69 | [gke-ai-troubleshooting-tpu-reservation-stockout](./01-cloud-infrastructure-google/gke-ai-troubleshooting-tpu-reservation-stockout/SKILL.md) | >- |
| 70 | [gke-ai-troubleshooting-tpu-slice-mig-stuck-updating](./01-cloud-infrastructure-google/gke-ai-troubleshooting-tpu-slice-mig-stuck-updating/SKILL.md) | >- |
| 71 | [gke-ai-troubleshooting-tpu-vbar-oom](./01-cloud-infrastructure-google/gke-ai-troubleshooting-tpu-vbar-oom/SKILL.md) | >- |
| 72 | [gke-ai-troubleshooting-tpu-vm-repair-stuck](./01-cloud-infrastructure-google/gke-ai-troubleshooting-tpu-vm-repair-stuck/SKILL.md) | >- |
| 73 | [gke-alert-configuration](./01-cloud-infrastructure-google/gke-alert-configuration/SKILL.md) | >- |
| 74 | [gke-app-onboarding](./01-cloud-infrastructure-google/gke-app-onboarding/SKILL.md) | >- |
| 75 | [gke-backup-dr](./01-cloud-infrastructure-google/gke-backup-dr/SKILL.md) | >- |
| 76 | [gke-basics](./01-cloud-infrastructure-google/gke-basics/SKILL.md) | >- |
| 77 | [gke-batch-hpc](./01-cloud-infrastructure-google/gke-batch-hpc/SKILL.md) | >- |
| 78 | [gke-capacity-triage](./01-cloud-infrastructure-google/gke-capacity-triage/SKILL.md) | >- |
| 79 | [gke-cluster-autoscaler](./01-cloud-infrastructure-google/gke-cluster-autoscaler/SKILL.md) | >- |
| 80 | [gke-cluster-creation](./01-cloud-infrastructure-google/gke-cluster-creation/SKILL.md) | >- |
| 81 | [gke-compute-classes](./01-cloud-infrastructure-google/gke-compute-classes/SKILL.md) | >- |
| 82 | [gke-cost-analysis](./01-cloud-infrastructure-google/gke-cost-analysis/SKILL.md) | >- |
| 83 | [gke-cost-optimization](./01-cloud-infrastructure-google/gke-cost-optimization/SKILL.md) | >- |
| 84 | [gke-custom-golden-image-discovery](./01-cloud-infrastructure-google/gke-custom-golden-image-discovery/SKILL.md) | >- |
| 85 | [gke-golden-path](./01-cloud-infrastructure-google/gke-golden-path/SKILL.md) | >- |
| 86 | [gke-kueue-troubleshooting](./01-cloud-infrastructure-google/gke-kueue-troubleshooting/SKILL.md) | Diagnose a GKE batch or AI workload (Job, JobSet, LeaderWorkerSet, RayJob, Kubeflow training jobs, or plain Pods) that is pending, suspended, stuck, evicted or misconfigured when Kueue manages it - from a live GKE cluster, a support bundle or exported controller/audit logs. Load it as soon as the investigation shows a Kueue footprint, even if the user never said "Kueue" - anything under kueue.x-k8s.io (labels, Pod scheduling gates, Workload/LocalQueue/ClusterQueue objects and their conditions), kueue-controller-manager events or logs, or a Job with spec.suspend=true together with a Workload object in its namespace. Scripts compact cluster state and logs into verifiable facts and validate the report, while the agent classifies the cause as Kueue configuration, Kueue defect, or outside Kueue. Don't use for workloads with no Kueue footprint (use gke-node-notready, gke-workload-scaling-troubleshooting, gke-ai-troubleshooting-tpu-reservation-stockout, or gke-ai-troubleshooting-jobset-interruption). |
| 87 | [gke-manifest-generation](./01-cloud-infrastructure-google/gke-manifest-generation/SKILL.md) | >- |
| 88 | [gke-multitenancy](./01-cloud-infrastructure-google/gke-multitenancy/SKILL.md) | >- |
| 89 | [gke-networking](./01-cloud-infrastructure-google/gke-networking/SKILL.md) | >- |
| 90 | [gke-node-notready](./01-cloud-infrastructure-google/gke-node-notready/SKILL.md) | >- |
| 91 | [gke-observability](./01-cloud-infrastructure-google/gke-observability/SKILL.md) | >- |
| 92 | [gke-platform-security](./01-cloud-infrastructure-google/gke-platform-security/SKILL.md) | >- |
| 93 | [gke-productionize](./01-cloud-infrastructure-google/gke-productionize/SKILL.md) | Orchestrates comprehensive production readiness reviews and assessments for GKE clusters and workloads across scalability, security, reliability, observability, backup/DR, and cost optimization. Use when asked to productionize, prepare, assess, audit, or review a GKE cluster or workload before going live to production. Don't use for deep-dive single-domain implementation (use specific domain skills like gke-workload-scaling, gke-platform-security, gke-workload-security, gke-service-networking, gke-reliability instead). |
| 94 | [gke-reliability](./01-cloud-infrastructure-google/gke-reliability/SKILL.md) | >- |
| 95 | [gke-service-networking](./01-cloud-infrastructure-google/gke-service-networking/SKILL.md) | >- |
| 96 | [gke-statefulset-without-probes](./01-cloud-infrastructure-google/gke-statefulset-without-probes/SKILL.md) | >- |
| 97 | [gke-storage](./01-cloud-infrastructure-google/gke-storage/SKILL.md) | >- |
| 98 | [gke-storage-troubleshooting](./01-cloud-infrastructure-google/gke-storage-troubleshooting/SKILL.md) | >- |
| 99 | [gke-unprotected-statefulset](./01-cloud-infrastructure-google/gke-unprotected-statefulset/SKILL.md) | >- |
| 100 | [gke-upgrades](./01-cloud-infrastructure-google/gke-upgrades/SKILL.md) | >- |
| 101 | [gke-workload-identity](./01-cloud-infrastructure-google/gke-workload-identity/SKILL.md) | >- |
| 102 | [gke-workload-scaling](./01-cloud-infrastructure-google/gke-workload-scaling/SKILL.md) | >- |
| 103 | [gke-workload-scaling-troubleshooting](./01-cloud-infrastructure-google/gke-workload-scaling-troubleshooting/SKILL.md) | >- |
| 104 | [gke-workload-security](./01-cloud-infrastructure-google/gke-workload-security/SKILL.md) | >- |
| 105 | [gke-workload-troubleshooting](./01-cloud-infrastructure-google/gke-workload-troubleshooting/SKILL.md) | >- |
| 106 | [google-cloud-filestore-auditing](./01-cloud-infrastructure-google/google-cloud-filestore-auditing/SKILL.md) | >- |
| 107 | [google-cloud-filestore-autoscale](./01-cloud-infrastructure-google/google-cloud-filestore-autoscale/SKILL.md) | >- |
| 108 | [google-cloud-filestore-log-troubleshooting](./01-cloud-infrastructure-google/google-cloud-filestore-log-troubleshooting/SKILL.md) | >- |
| 109 | [google-cloud-filestore-nfs-browser](./01-cloud-infrastructure-google/google-cloud-filestore-nfs-browser/SKILL.md) | >- |
| 110 | [google-cloud-global-frontend-configuration](./01-cloud-infrastructure-google/google-cloud-global-frontend-configuration/SKILL.md) | | |
| 111 | [google-cloud-networking-observability](./01-cloud-infrastructure-google/google-cloud-networking-observability/SKILL.md) | >- |
| 112 | [google-cloud-recipe-auth](./01-cloud-infrastructure-google/google-cloud-recipe-auth/SKILL.md) | Provides expert guidance on Identity and Access Management (IAM) and authenticating and authorizing to Google Cloud services and APIs, covering human users, service identities, Application Default Credentials (ADC), and best practices for secure access. |
| 113 | [google-cloud-recipe-foundation-builder](./01-cloud-infrastructure-google/google-cloud-recipe-foundation-builder/SKILL.md) | >- |
| 114 | [google-cloud-recipe-onboarding](./01-cloud-infrastructure-google/google-cloud-recipe-onboarding/SKILL.md) | >- |
| 115 | [google-cloud-release-radar](./01-cloud-infrastructure-google/google-cloud-release-radar/SKILL.md) | >- |
| 116 | [google-cloud-slo-alert-configuration](./01-cloud-infrastructure-google/google-cloud-slo-alert-configuration/SKILL.md) | >- |
| 117 | [google-cloud-solution-architecture](./01-cloud-infrastructure-google/google-cloud-solution-architecture/SKILL.md) | >- |
| 118 | [google-cloud-solution-event-driven-decoupling](./01-cloud-infrastructure-google/google-cloud-solution-event-driven-decoupling/SKILL.md) | >- |
| 119 | [google-cloud-solution-guided-gke-ai-migration](./01-cloud-infrastructure-google/google-cloud-solution-guided-gke-ai-migration/SKILL.md) | >- |
| 120 | [google-cloud-solution-n-tier-serverless-web-app](./01-cloud-infrastructure-google/google-cloud-solution-n-tier-serverless-web-app/SKILL.md) | >- |
| 121 | [google-cloud-storage-basics](./01-cloud-infrastructure-google/google-cloud-storage-basics/SKILL.md) | >- |
| 122 | [google-cloud-storage-bucket-architect](./01-cloud-infrastructure-google/google-cloud-storage-bucket-architect/SKILL.md) | >- |
| 123 | [google-cloud-storage-diagnostic](./01-cloud-infrastructure-google/google-cloud-storage-diagnostic/SKILL.md) | >- |
| 124 | [google-cloud-storage-fuse](./01-cloud-infrastructure-google/google-cloud-storage-fuse/SKILL.md) | >- |
| 125 | [google-cloud-waf-cost-optimization](./01-cloud-infrastructure-google/google-cloud-waf-cost-optimization/SKILL.md) | Evaluates Google Cloud workloads for cost efficiency and FinOps alignment using the Google Cloud Well-Architected Framework Cost Optimization pillar. Use when the user asks to analyze Google Cloud spend, reduce cloud bills, rightsize resources (for example, Compute, GKE, Storage, Databases), evaluate discount options (for example, CUDs, SUDs, Spot VMs), or eliminate idle capacity. Do not use for standalone product pricing lookups or non-cost architecture design. |
| 126 | [google-cloud-waf-operational-excellence](./01-cloud-infrastructure-google/google-cloud-waf-operational-excellence/SKILL.md) | >- |
| 127 | [google-cloud-waf-performance-optimization](./01-cloud-infrastructure-google/google-cloud-waf-performance-optimization/SKILL.md) | >- |
| 128 | [google-cloud-waf-reliability](./01-cloud-infrastructure-google/google-cloud-waf-reliability/SKILL.md) | >- |
| 129 | [google-cloud-waf-security](./01-cloud-infrastructure-google/google-cloud-waf-security/SKILL.md) | >- |
| 130 | [google-cloud-waf-sustainability](./01-cloud-infrastructure-google/google-cloud-waf-sustainability/SKILL.md) | >- |
| 131 | [iam-helper-for-policy-management](./01-cloud-infrastructure-google/iam-helper-for-policy-management/SKILL.md) | >- |
| 132 | [iam-helper-for-policy-simulator](./01-cloud-infrastructure-google/iam-helper-for-policy-simulator/SKILL.md) | >- |
| 133 | [iam-helper-for-privileged-access-management](./01-cloud-infrastructure-google/iam-helper-for-privileged-access-management/SKILL.md) | >- |
| 134 | [iam-helper-for-troubleshooting](./01-cloud-infrastructure-google/iam-helper-for-troubleshooting/SKILL.md) | >- |
| 135 | [iap-agent-platform-troubleshooting](./01-cloud-infrastructure-google/iap-agent-platform-troubleshooting/SKILL.md) | >- |
| 136 | [managed-airflow-dag-authoring](./01-cloud-infrastructure-google/managed-airflow-dag-authoring/SKILL.md) | >- |
| 137 | [managed-airflow-dag-troubleshooting](./01-cloud-infrastructure-google/managed-airflow-dag-troubleshooting/SKILL.md) | >- |
| 138 | [managed-airflow-migrations](./01-cloud-infrastructure-google/managed-airflow-migrations/SKILL.md) | Provides guidance for migrating Apache Airflow DAGs in Managed Service for Apache Airflow (MSAA; formerly Cloud Composer). Covers migration to Airflow 2.11.1 (MSAA Gen 2 and 3) and Airflow 3 (MSAA Gen 3), including environment inspection, GCS download/upload and scanning patterns for breaking changes. Use when migrating the DAG code to newer Airflow version. Don't use when checking DAG run failures unrelated to code migration. |
| 139 | [managed-airflow-recommendations](./01-cloud-infrastructure-google/managed-airflow-recommendations/SKILL.md) | >- |
| 140 | [servicehealth-incident-correlation](./01-cloud-infrastructure-google/servicehealth-incident-correlation/SKILL.md) | >- |
| 141 | [sign-in-with-google-web](./01-cloud-infrastructure-google/sign-in-with-google-web/SKILL.md) | >- |
| 142 | [spanner-basics](./01-cloud-infrastructure-google/spanner-basics/SKILL.md) | >- |
| 143 | [spanner-graph-query-tuning](./01-cloud-infrastructure-google/spanner-graph-query-tuning/SKILL.md) | >- |
| 144 | [spanner-graph-schema-best-practices](./01-cloud-infrastructure-google/spanner-graph-schema-best-practices/SKILL.md) | >- |
| 145 | [spanner-relational-to-graph](./01-cloud-infrastructure-google/spanner-relational-to-graph/SKILL.md) | >- |
| 146 | [workload-manager-basics](./01-cloud-infrastructure-google/workload-manager-basics/SKILL.md) | >- |

---

### [Artificial Intelligence & Machine Learning](./02-ai-and-machine-learning) (39 skills)

| No | Nama Skill | Deskripsi |
| :---: | :--- | :--- |
| 1 | [agent-orchestration-advisor](./02-ai-and-machine-learning/agent-orchestration-advisor/SKILL.md) | Design multi-agent AI workflows with clear boundaries, handoffs, and monitoring. Use when a complex PM task should run as parallel specialized agents instead of one linear process. |
| 2 | [agent-platform-access-audit](./02-ai-and-machine-learning/agent-platform-access-audit/SKILL.md) | >- |
| 3 | [agent-platform-agent-registry](./02-ai-and-machine-learning/agent-platform-agent-registry/SKILL.md) | >- |
| 4 | [agent-platform-alert-configuration](./02-ai-and-machine-learning/agent-platform-alert-configuration/SKILL.md) | >- |
| 5 | [agent-platform-architecture](./02-ai-and-machine-learning/agent-platform-architecture/SKILL.md) | >- |
| 6 | [agent-platform-autorater-customization](./02-ai-and-machine-learning/agent-platform-autorater-customization/SKILL.md) | >- |
| 7 | [agent-platform-deploy](./02-ai-and-machine-learning/agent-platform-deploy/SKILL.md) | >- |
| 8 | [agent-platform-endpoint-management](./02-ai-and-machine-learning/agent-platform-endpoint-management/SKILL.md) | >- |
| 9 | [agent-platform-eval-flywheel](./02-ai-and-machine-learning/agent-platform-eval-flywheel/SKILL.md) | >- |
| 10 | [agent-platform-inference](./02-ai-and-machine-learning/agent-platform-inference/SKILL.md) | >- |
| 11 | [agent-platform-migrate-from-ai-studio](./02-ai-and-machine-learning/agent-platform-migrate-from-ai-studio/SKILL.md) | >- |
| 12 | [agent-platform-model-registry](./02-ai-and-machine-learning/agent-platform-model-registry/SKILL.md) | >- |
| 13 | [agent-platform-prompt-management](./02-ai-and-machine-learning/agent-platform-prompt-management/SKILL.md) | >- |
| 14 | [agent-platform-rag-engine-management](./02-ai-and-machine-learning/agent-platform-rag-engine-management/SKILL.md) | >- |
| 15 | [agent-platform-skill-registry](./02-ai-and-machine-learning/agent-platform-skill-registry/SKILL.md) | > |
| 16 | [agent-platform-troubleshooting](./02-ai-and-machine-learning/agent-platform-troubleshooting/SKILL.md) | >- |
| 17 | [agent-platform-tuning](./02-ai-and-machine-learning/agent-platform-tuning/SKILL.md) | >- |
| 18 | [agent-platform-tuning-management](./02-ai-and-machine-learning/agent-platform-tuning-management/SKILL.md) | >- |
| 19 | [ai-shaped-readiness-advisor](./02-ai-and-machine-learning/ai-shaped-readiness-advisor/SKILL.md) | Assess whether your product work is AI-first or AI-shaped. Use when evaluating AI maturity and choosing the next team capability to build. |
| 20 | [bigquery-ai-ml](./02-ai-and-machine-learning/bigquery-ai-ml/SKILL.md) | >- |
| 21 | [developing-genkit-dart](./02-ai-and-machine-learning/developing-genkit-dart/SKILL.md) | >- |
| 22 | [developing-genkit-go](./02-ai-and-machine-learning/developing-genkit-go/SKILL.md) | >- |
| 23 | [developing-genkit-js](./02-ai-and-machine-learning/developing-genkit-js/SKILL.md) | >- |
| 24 | [developing-genkit-python](./02-ai-and-machine-learning/developing-genkit-python/SKILL.md) | >- |
| 25 | [gemini-agents-api](./02-ai-and-machine-learning/gemini-agents-api/SKILL.md) | Manages custom Agent resources on Gemini Enterprise Agent Platform. Use when the user wants to programmatically create, configure, list, update, or delete stateful, server-managed Agent resources (including mounting files, skills, and tools) before executing conversations. |
| 26 | [gemini-api](./02-ai-and-machine-learning/gemini-api/SKILL.md) | >- |
| 27 | [gemini-interactions-api](./02-ai-and-machine-learning/gemini-interactions-api/SKILL.md) | Guides the usage of Gemini Interactions API on Gemini Enterprise Agent Platform. Use when the user wants to use the stateful, server-managed Interactions API for multi-turn conversations, background execution, streaming, structured output, and function calling on the Agent Platform. |
| 28 | [gemini-live-api](./02-ai-and-machine-learning/gemini-live-api/SKILL.md) | >- |
| 29 | [gke-inference](./02-ai-and-machine-learning/gke-inference/SKILL.md) | >- |
| 30 | [google-agents-cli-onboarding](./02-ai-and-machine-learning/google-agents-cli-onboarding/SKILL.md) | >- |
| 31 | [google-cloud-solution-agentic-ai-bidirectional-streaming](./02-ai-and-machine-learning/google-cloud-solution-agentic-ai-bidirectional-streaming/SKILL.md) | >- |
| 32 | [google-cloud-solution-agentic-ai-borderless-data-lakehouse](./02-ai-and-machine-learning/google-cloud-solution-agentic-ai-borderless-data-lakehouse/SKILL.md) | >- |
| 33 | [google-cloud-solution-agentic-ai-data-science-workflow](./02-ai-and-machine-learning/google-cloud-solution-agentic-ai-data-science-workflow/SKILL.md) | >- |
| 34 | [google-cloud-solution-agentic-analytics-spark-knowledge-catalog](./02-ai-and-machine-learning/google-cloud-solution-agentic-analytics-spark-knowledge-catalog/SKILL.md) | >- |
| 35 | [google-cloud-solution-build-deploy-agents](./02-ai-and-machine-learning/google-cloud-solution-build-deploy-agents/SKILL.md) | >- |
| 36 | [google-cloud-solution-hybrid-search-alloydb](./02-ai-and-machine-learning/google-cloud-solution-hybrid-search-alloydb/SKILL.md) | >- |
| 37 | [google-cloud-solution-rag-enterprise-search-gke-sqldb](./02-ai-and-machine-learning/google-cloud-solution-rag-enterprise-search-gke-sqldb/SKILL.md) | >- |
| 38 | [pathways-workload](./02-ai-and-machine-learning/pathways-workload/SKILL.md) | >- |
| 39 | [prompt-engineer](./02-ai-and-machine-learning/prompt-engineer/SKILL.md) | Writes, refactors, and evaluates prompts for LLMs — generating optimized prompt templates, structured output schemas, evaluation rubrics, and test suites. Use when designing prompts for new LLM applications, refactoring existing prompts for better accuracy or token efficiency, implementing chain-of-thought or few-shot learning, creating system prompts with personas and guardrails, building JSON/function-calling schemas, or developing prompt evaluation frameworks to measure and improve model performance. |

---

### [Security, Pentest & SecOps](./03-security-and-penetration-testing) (33 skills)

| No | Nama Skill | Deskripsi |
| :---: | :--- | :--- |
| 1 | [cloud-saas-exposure](./03-security-and-penetration-testing/cloud-saas-exposure/SKILL.md) | Organization-grade cloud and supply-chain attack-surface discovery: S3/GCS/Azure Blob bucket discovery via observed-name mining (CNAME/cert-SAN/Wayback) and bounded two-class permutation (6 prefixes x 15 suffixes on trusted tokens, bounded target-bound expansion on subdomain stems), existence (HEAD/GET) vs public-listing confirmation, object-key triage into 9 value tiers (database dumps, credentials, IaC state, kubeconfig, VCS dirs, config, archives, PII, logs), dangling-CNAME bucket-takeover detection, and the ownership-gated severity model that stops an unattributable public bucket from becoming a false CRITICAL; the fully offline AWS-account-ID recovery from a leaked AKIA/ASIA/AROA access key (base32 decode, runnable stdlib Python, canonical test vector, AWS-documentation-example-ID screening); dependency-confusion confirmation for npm/PyPI (internal-signal classifier -- private-registry binding vs org-namespace match -- paired with a read-only public-registry 404 check and the npm scope-claimability nuance the public search API misses); and passive cloud-native/container/Kubernetes/CI control-plane fingerprinting (Lambda URLs, API Gateway, Cloud Run, App Service, kubelet/etcd/K8s API/dashboard, Jenkins/GitLab/Argo CD) as an org-attribution and exposure surface. Passive/discovery only -- no exploitation, no credential submission, no active control-plane confirmation (a stage-6 validate_cloud active tier is described but out of scope). Use when enumerating a target's cloud storage footprint, recovering an AWS account ID from a leaked key, confirming a supply-chain dependency-confusion vector, or fingerprinting cloud-native/K8s/CI infrastructure for an authorized external recon engagement. |
| 2 | [continuous-exposure-monitoring](./03-security-and-penetration-testing/continuous-exposure-monitoring/SKILL.md) | Turns one-shot external recon into a continuous monitoring program. Covers the scheduled re-scan-and-diff loop (baseline snapshot -> interval sleep -> re-scan -> asset/finding delta -> threshold-gated webhook alert), the scan-to-scan diff engine (new/removed/changed assets by a tracked-attribute table, new/resolved findings by a stable cross-scan fingerprint), adversary CTI / chatter monitoring across six public feeds (ransomwatch, ransomware.live, HackerNews Algolia search, Reddit security-subreddit RSS, GitHub Gist code-search, public Telegram channel scraping) with a source-kind-aware severity engine (leak-site/forum/telegram/paste tiers, CRITICAL through INFO), literal/glob/regex watchlist pattern matching, full-corpus capture with retroactive rescan on new watchlist entries, infrastructure-tracking-over-time discipline (certificate-transparency, passive-DNS, port/service, and typosquat re-enumeration cadence, and what a genuine 'perimeter drift' event looks like in the diff output), a five-state finding-lifecycle state machine (open/triaged/risk_accepted/resolved/false_positive) with per-severity SLA and fingerprint-based cross-scan dedup and auto-resolve/reopen rules, the alert-fatigue trap where a lifecycle-unaware rule re-fires on an already-accepted finding, a durable retry/backoff alert-outbox pattern ('queued is not delivered'), and copy-paste bash-cron plus PowerShell-Scheduled-Task recipes for a re-scan+diff loop with the Slack-compatible webhook payload shape. Passive OSINT and analysis only -- no new active-intrusion technique. Use when setting up ongoing monitoring for a retainer or MSSP engagement, tuning alert thresholds to avoid fatigue, triaging a finding's lifecycle status, investigating adversary chatter about a brand, building a 'what changed on the perimeter since last week' report, or deciding whether a persisting finding should re-alert. |
| 3 | [detection-engineering-coverage-evaluation](./03-security-and-penetration-testing/detection-engineering-coverage-evaluation/SKILL.md) | >- |
| 4 | [dpop-adoption](./03-security-and-penetration-testing/dpop-adoption/SKILL.md) | >- |
| 5 | [email-domain-security](./03-security-and-penetration-testing/email-domain-security/SKILL.md) | Rigorous, defensible email-spoofability verdict and SPF supply-chain risk analysis computed from published DNS alone. Deepens the record-level SPF/DMARC/DKIM/BIMI/MTA-STS/DNSSEC fetch recipes in the offensive-osint arsenal (§16.14) with the reasoning that section doesn't do: a priority-ordered composite verdict for whether an attacker can actually land header-From-spoofed mail in an inbox, and by which vector (exact-domain vs subdomain) — grounded in the single most-misunderstood distinction in email security: the envelope MAIL FROM that SPF authenticates vs the visible header From: that only DMARC governs. Explains precisely why SPF -all/~all alone is NOT spoof-proof without DMARC enforcement, and why SPF +all bypasses DMARC even under p=reject pct=100. Covers RFC 7208 §4.6.4's 10-DNS-lookup / 2-void-lookup PermError fail-open condition with a runnable stdlib-only lookup-counter script, plus the SPF-include-takeover supply-chain vector (an attacker re-registering a dead include inherits SPF-pass authority over the victim domain) with strict transient-vs-NXDOMAIN discrimination discipline so a temporary SERVFAIL is never mistaken for a takeover lead. Fully passive: DNS TXT reads only, no mail sent, no RCPT TO probe, no API keys. Use when auditing a domain's real spoofing resistance (not just its published records), explaining to a client why 'we have SPF -all' does not mean they're covered, investigating an SPF PermError or an unusually long include chain, evaluating a dead SPF include as a takeover lead, or writing a defensible spoofability finding for a deliverable. |
| 6 | [exploit-file-download](./03-security-and-penetration-testing/exploit-file-download/SKILL.md) | 任意文件下载与本地文件包含 (LFI) 漏洞检测和利用工具。使用 curl、ffuf、wget 等工具测试文件下载漏洞，支持路径遍历、伪协议利用、敏感文件读取。当用户需要测试文件下载功能、检测 LFI 漏洞、读取服务器敏感文件时使用此技能。 |
| 7 | [exploit-lfi](./03-security-and-penetration-testing/exploit-lfi/SKILL.md) | 本地文件包含 (LFI) 漏洞检测和利用工具。使用 curl、ffuf 等工具测试 LFI 漏洞，支持路径遍历、PHP 伪协议利用、日志投毒 RCE、敏感文件读取。当用户需要检测 LFI 漏洞、利用文件包含漏洞读取服务器文件时使用此技能。 |
| 8 | [exploit-sqli](./03-security-and-penetration-testing/exploit-sqli/SKILL.md) | SQL injection detection and exploitation using sqlmap, manual techniques, and custom payloads. Use this skill when user needs to test for SQL injection vulnerabilities, extract database information, or exploit SQLi in parameters, headers, or cookies. |
| 9 | [exploit-xss](./03-security-and-penetration-testing/exploit-xss/SKILL.md) | Cross-site scripting (XSS) vulnerability detection and exploitation. Supports reflected XSS, stored XSS, DOM-based XSS, and blind XSS testing. Use this skill when user mentions XSS, cross-site scripting, script injection, or needs to test JavaScript injection in parameters, forms, headers, or DOM sources. |
| 10 | [exposure-risk-quantification](./03-security-and-penetration-testing/exposure-risk-quantification/SKILL.md) | FAIR-aligned exposure quantification: turns a pile of recon findings into a defensible 0-100 + A-F org risk score (Likelihood x Impact, three ownership-aware factors: exposure/threat/impact), an ownership + proof demotion cap so unproven or weakly-owned findings can't inflate the number, a $-denominated FAIR loss-magnitude estimate (IBM/Ponemon per-record cost bands, cross-source record dedup, threat-factor annualization), attack-path amplification (curated red-team chain catalog + generic graph-walk engine, with a kill-chain vs shared-fate honesty gate), and a board-ready one-pager deliverable (hero $ + letter grade + top-3 findings + top attack path + the ask). Extends osint-methodology's severity rubric and client deliverable templates with quantification. Passive analysis only -- operates on findings already collected, no target traffic, no API keys. Use when asked to score risk, quantify exposure, estimate breach cost, build a board report, translate technical findings to dollars, or explain why a grade or dollar figure came out the way it did. |
| 11 | [google-cloud-scc-query](./03-security-and-penetration-testing/google-cloud-scc-query/SKILL.md) | >- |
| 12 | [google-cloud-scc-remediation](./03-security-and-penetration-testing/google-cloud-scc-remediation/SKILL.md) | >- |
| 13 | [google-cloud-solution-multi-agent-security](./03-security-and-penetration-testing/google-cloud-solution-multi-agent-security/SKILL.md) | >- |
| 14 | [identity-provider-recon](./03-security-and-penetration-testing/identity-provider-recon/SKILL.md) | Organization-grade identity-fabric mapping: tenant/federation fingerprinting and the pre-auth user-ENUMERATION oracle methodology — enumeration and fingerprint only, never credential submission. Covers domain-to-tenant resolution (Microsoft getuserrealm.srf Managed/Federated namespace check, Entra OIDC metadata tenant-GUID extraction, Autodiscover v2), keyless Microsoft tenant-federation mapping (GetFederationInformation SOAP -> sibling-domain discovery, discover-only ROE, FEDERATED_WITH provenance edge held out of attack-path pivoting), Okta org-slug derivation + OIDC fingerprint + governed custom-domain enumeration, ADFS passive/active fingerprint + version inference, Google Workspace MX-correlated detection, generic OIDC (Auth0/Keycloak/Ping Identity/OneLogin/Duo) discovery, SAML metadata (5 paths), Azure AD Seamless-SSO Negotiate-challenge detection, Microsoft Defender for Identity (MDI) sensor-API presence check, the user-enumeration oracle methodology for Microsoft GetCredentialType (IfExistsResult semantics: exists / doesn't-exist / exists-in-federated-tenant / throttled) and Okta /api/v1/authn (errorCode differential), Medium-detectability discipline with a hard 20-candidate-per-tenant cap and admin/role interest-based ranking, and name x confirmed-email-pattern login-candidate synthesis that FAILS CLOSED with zero output when no org pattern is confirmed. Grounded directly in a production ASM implementation's sso_idp.py, tenant_recon.py, and core/email_patterns.py modules. Deepens — does not duplicate — offensive-osint skill's Identity Fabric endpoint reference with the tenant-federation MAP, the oracle WORKFLOW, and the candidate-SYNTHESIS methodology that reference lacks. Use when fingerprinting an organization's identity provider, mapping its tenant/federation boundary, running an authorized pre-auth user-enumeration pass, or synthesizing login candidates from harvested names to feed that oracle — never for password spray, credential submission, or auth bypass. |
| 15 | [offensive-osint](./03-security-and-penetration-testing/offensive-osint/SKILL.md) | Operational arsenal for external red-team and bug-bounty reconnaissance. Concrete wordlists (28 Swagger paths, 13 GraphQL paths, 35 high-risk ports, 6 missing-header findings, 15 always-on HTTP checks, 5 SAML paths, cloud bucket permutations, JS guess-paths, vendor product fingerprints for Citrix/F5/Pulse/Fortinet/Cisco/PaloAlto/VMware/Exchange, cloud-native service fingerprints, container/K8s exposure paths, CI/CD platform paths, documentation/wiki leak paths, WHOIS/RDAP, DNS record catalog, Wayback CDX recipes), 80-pattern secret-regex catalog (incl. modern AI API keys: Anthropic/OpenAI/HuggingFace/Cloudflare/DigitalOcean/npm/PyPI/Docker Hub/Atlassian/DataDog/Sentry/ngrok; plus a provider-expansion tier: Postman PMAK/GitLab/Square/Shopify/Mailchimp/PagerDuty/Asana/Databricks/Grafana/Terraform Cloud/Fastly/Algolia/Segment/Airtable/GCP+Google OAuth/Azure AD/Facebook OAuth/RubyGems/JFrog/Okta/Slack app-level/Dropbox/Doppler/HashiCorp Vault/Firebase Cloud Messaging), 80+ dork corpus across 9 categories, GitHub code-search dorks, copy-paste curl/httpie probes for every check, post-discovery enumeration workflows (AWS/GitHub/Slack/JWT/PMAK/Anthropic/OpenAI), endpoint interest scoring rubric (0–100), mobile app ownership confidence + APK static-analysis pipeline (acquisition, apktool/aapt2/jadx/androguard decompile, manifest exported-component/deep-link/misconfig extraction, Firebase config, network-security-config, embedded-secret scan), identity-fabric endpoints (Entra/Okta/ADFS/Google/SAML/M365 Teams+SharePoint+OneDrive+OAuth + user-enum), GraphQL field-suggestion enumeration when introspection disabled, 9 read-only secret validators (Postman/AWS/GitHub/Slack/Anthropic/OpenAI/npm/Atlassian/DataDog), Postman workspace search (verified endpoint), Stack Exchange sweep, public SaaS dorks, email security analysis (SPF/DMARC/DKIM/BIMI/MTA-STS/DNSSEC), origin-discovery / CDN bypass techniques, TLS deep audit (sslyze/testssl.sh/JA3/JA4), reverse-DNS sweep + IPv6 enum, vulnerability prioritization data sources (NVD/EPSS/CISA KEV/ExploitDB/Metasploit), 27 attack-path hint templates, 80+ severity-matrix examples, LinkedIn employee enumeration, job posting tech-stack analysis, Slack/Discord workspace discovery, package registry leak hunting (npm/PyPI/Docker Hub/Quay/GHCR), sat imagery for physical recon, tooling quick-install one-liners, sector-specific recon notes (healthcare/finance/ICS-SCADA/IoT/government), runnable stdlib-only secret_scan.py helper, plus the existing tool references for username/email/phone/people/social/breach/infrastructure/crypto/media/geospatial/AI/archiving/automation. Use when you need concrete probe paths, regexes, payloads, scoring rules, curl one-liners, and tool URLs for an authorized external recon engagement. |
| 16 | [org-attack-surface](./03-security-and-penetration-testing/org-attack-surface/SKILL.md) | Org-grade attack-surface mapping: given a company's legal identity, discover its ENTIRE owned internet footprint — corporate family -> owned domains -> owned netblocks/ASN -> live assets — with attribution discipline, not just DNS breadth. The org-first attribution pyramid (legal entity -> LEI/registration -> corporate family -> owned domains -> owned netblocks/ASN -> live assets). Corporate-identity resolution via the GLEIF LEI API (legal name -> LEI, exact-LEI direct-children expansion, downward-only depth-capped BFS, NEVER a name re-resolution), SEC-EDGAR full-text search + Exhibit-21 subsidiary entity names, OpenCorporates entity corroboration, Wikidata SPARQL corporate graph (P856/P355/P749/P1830). Domain attribution via reverse-WHOIS (WhoisXML preview-then-purchase quota guard, SecurityTrails associated-domains — both paid), crt.sh O= certificate-transparency organization pivot (keyless), infrastructure correlation (shared NS/MX/SaaS-TXT, netblock membership, reverse-DNS PTR), and the independent-evidence combiner (1-prod(1-w_i), rule of three, OwnerTier NONE/WEAK/MODERATE/STRONG/CONFIRMED) — discover-only `related:` candidates are NEVER auto-scanned. Netblock/ASN attribution via org-first RIR queries (ARIN Whois-RWS org-handle search, RIPE DB organisation + inverse-org search) that recover 'dark netblocks' with no DNS link to the seed, ASN discovery (RIPEstat + BGPView union), the HYPERSCALER-SCOPE GUARD (never attribute a whole AWS/GCP/Azure/Cloudflare announced range to a tenant — keep only the seed-containing block, tag shared_hosting_cdn), and org-identity-seeded internet-scan-index queries (Shodan/Censys/ZoomEye/FOFA/BinaryEdge org: filters + an always-on keyless crt.sh fallback). Promote-to-scan triage ranks forgotten discover-only netblocks by remote-access exposure (gateway-vendor/KEV/control-plane/datastore port scoring) into an operator queue. Attribution confidence rubric + anti-patterns (namesake grafting via GLEIF name re-resolution, single-signal ownership, hyperscaler over-attribution, privacy-WHOIS pivot poisoning, RIR org-name collisions). Passive/keyless-first OSINT only — every paid-key dependency is enrichment on top of a keyless core, never a hard requirement. Use when mapping an organization's full corporate-family internet footprint, resolving a legal entity to its LEI/subsidiaries, discovering domains/netblocks/ASNs an org owns beyond its one seed domain, auditing M&A/shadow-IT sprawl, or scoping an engagement that starts from a company NAME rather than a domain. |
| 17 | [osint-autopilot](./03-security-and-penetration-testing/osint-autopilot/SKILL.md) | End-to-end external OSINT engagement autopilot. Run the FULL osint-methodology pipeline to completion in ONE go for an authorized domain — engagement folder, Stages 1-5 (seed, expansion, enrichment, exposure, convergence), multi-agent per-host content+JS fan-out, headline verification, auto-generated findings, and a consolidated multi-tab .xlsx deliverable. Stops ONLY for Stage 6 (active exploitation) arming and out-of-scope sibling assets. Use whenever asked to "run OSINT / recon / attack-surface" on a target — do NOT deliver a thin passive first pass. |
| 18 | [osint-methodology](./03-security-and-penetration-testing/osint-methodology/SKILL.md) | Comprehensive OSINT methodology for external red-team operations and authorized attack-surface assessments. Covers the 6-stage recon pipeline (seed → asset expansion → enrichment → exposure analysis → convergence → operator-armed active validation) with connector-resilience and stage-vs-gating discipline, asset-graph discipline, severity rubric, confidence upgrade workflows, time budgeting, identity-fabric mapping, breach×identity correlation with per-person identity dossiers, detectability tagging, detection-aware probing, WAF/CDN bypass, vulnerability prioritization, phishing infrastructure planning, bug bounty submission, and client deliverable templates. Use when planning or executing reconnaissance against authorized targets, mapping an organization's external attack surface, investigating a person/entity, or producing client deliverables. |
| 19 | [pentest-report](./03-security-and-penetration-testing/pentest-report/SKILL.md) | 按照标准格式生成渗透测试报告，包含项目信息表、漏洞发现清单、漏洞详情（含属性表、描述、复现步骤、证据截图、修复建议）、附录（风险等级定义、CVSS说明、词汇表）。当用户要求生成渗透测试报告、安全测试报告、漏洞报告时使用此技能。严格遵循项目模板目录中的标准格式。 |
| 20 | [recon-dir-scan](./03-security-and-penetration-testing/recon-dir-scan/SKILL.md) | Directory and file enumeration using ffuf, gobuster, dirsearch, and feroxbuster. Use this skill when user needs to discover hidden directories, enumerate files, find backup files, or map application structure through path fuzzing. |
| 21 | [recon-fingerprint](./03-security-and-penetration-testing/recon-fingerprint/SKILL.md) | Web fingerprinting and WAF detection using wafw00f, whatweb, nuclei, and httpx. Use this skill when user needs to identify web technologies, detect WAF/CDN, analyze server headers, or fingerprint web applications and frameworks. |
| 22 | [recon-port-scan](./03-security-and-penetration-testing/recon-port-scan/SKILL.md) | Port scanning and service identification using nmap, masscan, and rustscan. Use this skill when user needs to discover open ports, identify running services, detect service versions, or fingerprint operating systems on target hosts. |
| 23 | [recon-subdomain](./03-security-and-penetration-testing/recon-subdomain/SKILL.md) | Subdomain enumeration and DNS reconnaissance using subfinder, amass, dnsx, and other tools. Use this skill when user needs to discover subdomains, perform DNS enumeration, gather DNS records, or find hidden subdomains of a target domain. |
| 24 | [results-storage](./03-security-and-penetration-testing/results-storage/SKILL.md) | SQLite-based persistent storage and reporting system for penetration testing results. Use this skill when user needs to store scan results, query vulnerabilities, generate reports, or manage pentest data across sessions. |
| 25 | [run-claude-osint](./03-security-and-penetration-testing/run-claude-osint/SKILL.md) | Build, validate, and run the claude-osint skills repo — check SKILL.md frontmatter, run the secret_scan.py and h1_reference.py helpers, run sync-skill-content.sh, run the smoke test. Use when asked to run, build, test, validate, or smoke-test claude-osint or its OSINT skills/scripts. |
| 26 | [secops-cases](./03-security-and-penetration-testing/secops-cases/SKILL.md) | >- |
| 27 | [secops-detection-engineering](./03-security-and-penetration-testing/secops-detection-engineering/SKILL.md) | >- |
| 28 | [secops-hunt](./03-security-and-penetration-testing/secops-hunt/SKILL.md) | >- |
| 29 | [secops-investigate](./03-security-and-penetration-testing/secops-investigate/SKILL.md) | >- |
| 30 | [secops-triage](./03-security-and-penetration-testing/secops-triage/SKILL.md) | >- |
| 31 | [secure-code-guardian](./03-security-and-penetration-testing/secure-code-guardian/SKILL.md) | Use when implementing authentication/authorization, securing user input, or preventing OWASP Top 10 vulnerabilities — including custom security implementations such as hashing passwords with bcrypt/argon2, sanitizing SQL queries with parameterized statements, configuring CORS/CSP headers, validating input with Zod, and setting up JWT tokens. Invoke for authentication, authorization, input validation, encryption, OWASP Top 10 prevention, secure session management, and security hardening. For pre-built OAuth/SSO integrations or standalone security audits, consider a more specialized skill. |
| 32 | [security-audit](./03-security-and-penetration-testing/security-audit/SKILL.md) | Security guidance and vulnerability review for codebases, APIs, services, CLI tools, libraries, and daemons. Use for security questions, focused reviews, vulnerability research, security audits, or pen tests. Run the complete workflow only for explicit codebase audit or pen-test requests, full/comprehensive/end-to-end reviews, or requested report artifacts. |
| 33 | [security-reviewer](./03-security-and-penetration-testing/security-reviewer/SKILL.md) | Identifies security vulnerabilities, generates structured audit reports with severity ratings, and provides actionable remediation guidance. Use when conducting security audits, reviewing code for vulnerabilities, or analyzing infrastructure security. Invoke for SAST scans, penetration testing, DevSecOps practices, cloud security reviews, dependency audits, secrets scanning, or compliance checks. Produces vulnerability reports, prioritized recommendations, and compliance checklists. |

---

### [Software Engineering & Database Architecture](./04-software-engineering-and-development) (22 skills)

| No | Nama Skill | Deskripsi |
| :---: | :--- | :--- |
| 1 | [api-designer](./04-software-engineering-and-development/api-designer/SKILL.md) | Use when designing REST or GraphQL APIs, creating OpenAPI specifications, or planning API architecture. Invoke for resource modeling, versioning strategies, pagination patterns, error handling standards. |
| 2 | [architecture-designer](./04-software-engineering-and-development/architecture-designer/SKILL.md) | Use when designing new high-level system architecture, reviewing existing designs, or making architectural decisions. Invoke to create architecture diagrams, write Architecture Decision Records (ADRs), evaluate technology trade-offs, design component interactions, and plan for scalability. Use for system design, architecture review, microservices structuring, ADR authoring, scalability planning, and infrastructure pattern selection — distinct from code-level design patterns or database-only design tasks. |
| 3 | [atlassian-mcp](./04-software-engineering-and-development/atlassian-mcp/SKILL.md) | Integrates with Atlassian products to manage project tracking and documentation via MCP protocol. Use when querying Jira issues with JQL filters, creating and updating tickets with custom fields, searching or editing Confluence pages with CQL, managing sprints and backlogs, setting up MCP server authentication, syncing documentation, or debugging Atlassian API integrations. |
| 4 | [brief-ku](./04-software-engineering-and-development/brief-ku/SKILL.md) | Mengubah ide aplikasi singkat menjadi PRD dan spesifikasi teknis siap implementasi. |
| 5 | [cli-developer](./04-software-engineering-and-development/cli-developer/SKILL.md) | Use when building CLI tools, implementing argument parsing, or adding interactive prompts. Invoke for parsing flags and subcommands, displaying progress bars and spinners, generating bash/zsh/fish completion scripts, CLI design, shell completions, and cross-platform terminal applications using commander, click, typer, or cobra. |
| 6 | [code-documenter](./04-software-engineering-and-development/code-documenter/SKILL.md) | Generates, formats, and validates technical documentation — including docstrings, OpenAPI/Swagger specs, JSDoc annotations, doc portals, and user guides. Use when adding docstrings to functions or classes, creating API documentation, building documentation sites, or writing tutorials and user guides. Invoke for OpenAPI/Swagger specs, JSDoc, doc portals, getting started guides. |
| 7 | [context7-cli](./04-software-engineering-and-development/context7-cli/SKILL.md) | Use the ctx7 CLI to fetch library documentation, manage AI coding skills, and configure Context7 MCP. Activate when the user mentions "ctx7" or "context7", needs current docs for any library, wants to install/search/generate skills, or needs to set up Context7 for their AI coding agent. |
| 8 | [context7-mcp](./04-software-engineering-and-development/context7-mcp/SKILL.md) | This skill should be used when the user asks about libraries, frameworks, API references, or needs code examples. Activates for setup questions, code generation involving libraries, or mentions of specific frameworks like React, Vue, Next.js, Prisma, Supabase, etc. |
| 9 | [debugging-wizard](./04-software-engineering-and-development/debugging-wizard/SKILL.md) | Parses error messages, traces execution flow through stack traces, correlates log entries to identify failure points, and applies systematic hypothesis-driven methodology to isolate and resolve bugs. Use when investigating errors, analyzing stack traces, finding root causes of unexpected behavior, troubleshooting crashes, or performing log analysis, error investigation, or root cause analysis. |
| 10 | [find-docs](./04-software-engineering-and-development/find-docs/SKILL.md) | >- |
| 11 | [generative_ui](./04-software-engineering-and-development/generative_ui/SKILL.md) | How to render rich interactive HTML widgets inline in the chat or as standalone artifacts. Use this skill when you want to show the user diagrams, data visualizations, interactive controls, educational walkthroughs, or any rich visual content beyond plain text and markdown. |
| 12 | [mcp-app-development](./04-software-engineering-and-development/mcp-app-development/SKILL.md) | >- |
| 13 | [mcp-developer](./04-software-engineering-and-development/mcp-developer/SKILL.md) | Use when building, debugging, or extending MCP servers or clients that connect AI systems with external tools and data sources. Invoke to implement tool handlers, configure resource providers, set up stdio/HTTP/SSE transport layers, validate schemas with Zod or Pydantic, debug protocol compliance issues, or scaffold complete MCP server/client projects using TypeScript or Python SDKs. |
| 14 | [migrate-to-rust](./04-software-engineering-and-development/migrate-to-rust/SKILL.md) | >- |
| 15 | [pandas-pro](./04-software-engineering-and-development/pandas-pro/SKILL.md) | Performs pandas DataFrame operations for data analysis, manipulation, and transformation. Use when working with pandas DataFrames, data cleaning, aggregation, merging, or time series analysis. Invoke for data manipulation tasks such as joining DataFrames on multiple keys, pivoting tables, resampling time series, handling NaN values with interpolation or forward-fill, groupby aggregations, type conversion, or performance optimization of large datasets. |
| 16 | [plugin](./04-software-engineering-and-development/plugin/SKILL.md) | How to manage and create plugins — namespaced bundles of skills, agents, rules, MCP servers and hooks that install, enable and disable as a single unit. Use this skill when the user wants to enable, disable, install or uninstall a plugin, when they want to create a new plugin, or when a new customization should be packaged into a plugin rather than left loose. Also triggered by the /plugin slash command. Don't use for the underlying customization system itself — discovery roots, loading priority, or authoring a standalone skill, agent, rule, hook or MCP server outside a plugin; see the customizations guide skill for those. |
| 17 | [postgres-pro](./04-software-engineering-and-development/postgres-pro/SKILL.md) | Use when optimizing PostgreSQL queries, configuring replication, or implementing advanced database features. Invoke for EXPLAIN analysis, JSONB operations, extension usage, VACUUM tuning, performance monitoring. |
| 18 | [python-pro](./04-software-engineering-and-development/python-pro/SKILL.md) | Use when building Python 3.11+ applications requiring type safety, async programming, or robust error handling. Generates type-annotated Python code, configures mypy in strict mode, writes pytest test suites with fixtures and mocking, and validates code with black and ruff. Invoke for type hints, async/await patterns, dataclasses, dependency injection, logging configuration, and structured error handling. |
| 19 | [spec-miner](./04-software-engineering-and-development/spec-miner/SKILL.md) | Reverse-engineering specialist that extracts specifications from existing codebases. Use when working with legacy or undocumented systems, inherited projects, or old codebases with no documentation. Invoke to map code dependencies, generate API documentation from source, identify undocumented business logic, figure out what code does, or create architecture documentation from implementation. Trigger phrases: reverse engineer, old codebase, no docs, no documentation, figure out how this works, inherited project, legacy analysis, code archaeology, undocumented features. |
| 20 | [sql-pro](./04-software-engineering-and-development/sql-pro/SKILL.md) | Optimizes SQL queries, designs database schemas, and troubleshoots performance issues. Use when a user asks why their query is slow, needs help writing complex joins or aggregations, mentions database performance issues, or wants to design or migrate a schema. Invoke for complex queries, window functions, CTEs, indexing strategies, query plan analysis, covering index creation, recursive queries, EXPLAIN/ANALYZE interpretation, before/after query benchmarking, or migrating queries between database dialects (PostgreSQL, MySQL, SQL Server, Oracle). |
| 21 | [test-master](./04-software-engineering-and-development/test-master/SKILL.md) | Generates test files, creates mocking strategies, analyzes code coverage, designs test architectures, and produces test plans and defect reports across functional, performance, and security testing disciplines. Use when writing unit tests, integration tests, or E2E tests; creating test strategies or automation frameworks; analyzing coverage gaps; performance testing with k6 or Artillery; security testing with OWASP methods; debugging flaky tests; or working on QA, regression, test automation, quality gates, shift-left testing, or test maintenance. |
| 22 | [ui-plugin-navigation](./04-software-engineering-and-development/ui-plugin-navigation/SKILL.md) | Discover UI plugin panels relevant to the current task and surface a one-click pill in chat to open (toggle) them in the side pane. Use when a running UI plugin's panel would help with what the user is doing, or right after the user enables a new UI plugin pane and a shortcut to open it is handy. |

---

### [DevOps, CI/CD, SRE & Reverse Engineering](./05-devops-cicd-and-sre) (15 skills)

| No | Nama Skill | Deskripsi |
| :---: | :--- | :--- |
| 1 | [code-reviewer](./05-devops-cicd-and-sre/code-reviewer/SKILL.md) | Analyzes code diffs and files to identify bugs, security vulnerabilities (SQL injection, XSS, insecure deserialization), code smells, N+1 queries, naming issues, and architectural concerns, then produces a structured review report with prioritized, actionable feedback. Use when reviewing pull requests, conducting code quality audits, identifying refactoring opportunities, or checking for security issues. Invoke for PR reviews, code quality checks, refactoring suggestions, review code, code quality. Complements specialized skills (security-reviewer, test-master) by providing broad-scope review across correctness, performance, maintainability, and test coverage in a single pass. |
| 2 | [dbt-sf-to-bq-translator](./05-devops-cicd-and-sre/dbt-sf-to-bq-translator/SKILL.md) | >- |
| 3 | [devops-engineer](./05-devops-cicd-and-sre/devops-engineer/SKILL.md) | Creates Dockerfiles, configures CI/CD pipelines, writes Kubernetes manifests, and generates Terraform/Pulumi infrastructure templates. Handles deployment automation, GitOps configuration, incident response runbooks, and internal developer platform tooling. Use when setting up CI/CD pipelines, containerizing applications, managing infrastructure as code, deploying to Kubernetes clusters, configuring cloud platforms, automating releases, or responding to production incidents. Invoke for pipelines, Docker, Kubernetes, GitOps, Terraform, GitHub Actions, on-call, or platform engineering. |
| 4 | [gerrit-code-review](./05-devops-cicd-and-sre/gerrit-code-review/SKILL.md) | >- |
| 5 | [google-cicd-deploy](./05-devops-cicd-and-sre/google-cicd-deploy/SKILL.md) | >- |
| 6 | [google-cicd-pipeline-design](./05-devops-cicd-and-sre/google-cicd-pipeline-design/SKILL.md) | >- |
| 7 | [google-cicd-release-orchestration](./05-devops-cicd-and-sre/google-cicd-release-orchestration/SKILL.md) | >- |
| 8 | [google-cicd-terraform](./05-devops-cicd-and-sre/google-cicd-terraform/SKILL.md) | >- |
| 9 | [monitoring-expert](./05-devops-cicd-and-sre/monitoring-expert/SKILL.md) | Configures monitoring systems, implements structured logging pipelines, creates Prometheus/Grafana dashboards, defines alerting rules, and instruments distributed tracing. Implements Prometheus/Grafana stacks, conducts load testing, performs application profiling, and plans infrastructure capacity. Use when setting up application monitoring, adding observability to services, debugging production issues with logs/metrics/traces, running load tests with k6 or Artillery, profiling CPU/memory bottlenecks, or forecasting capacity needs. |
| 10 | [permissioned-github](./05-devops-cicd-and-sre/permissioned-github/SKILL.md) | Guidelines for interacting with GitHub and request permissions from the user when commands fail due to restrictions in the agent environment. |
| 11 | [rea-changelog-update](./05-devops-cicd-and-sre/rea-changelog-update/SKILL.md) | Prepare or rewrite REA release changelogs and GitHub release notes from pinned Git history, with verified contributor thanks and Release Please synchronization. |
| 12 | [rea-ci-tests-audit](./05-devops-cicd-and-sre/rea-ci-tests-audit/SKILL.md) | Audit REA CI and test suites for correctness, fixture drift, false passes, and measured performance; use for suite or workflow investigations and efficiency changes, rather than ordinary feature testing or a single test failure. |
| 13 | [rea-tool-design](./05-devops-cicd-and-sre/rea-tool-design/SKILL.md) | Design or change REA investigation tools, CLI/MCP contracts, provider capabilities, and Evidence semantics. |
| 14 | [reverse-engineer-anything](./05-devops-cicd-and-sre/reverse-engineer-anything/SKILL.md) | Reverse engineer native, managed, Electron/JavaScript, packaged, firmware, and browser targets with REA. Use shipped-artifact or requested runtime evidence to explain features, compare versions, decompile code, or guide a reconstruction. Skip REA for ordinary source-repository architecture analysis. |
| 15 | [sre-engineer](./05-devops-cicd-and-sre/sre-engineer/SKILL.md) | Defines service level objectives, creates error budget policies, designs incident response procedures, develops capacity models, and produces monitoring configurations and automation scripts for production systems. Use when defining SLIs/SLOs, managing error budgets, building reliable systems at scale, incident management, chaos engineering, toil reduction, or capacity planning. |

---

### [Product Management, UX & Business Strategy](./06-product-management-and-strategy) (70 skills)

| No | Nama Skill | Deskripsi |
| :---: | :--- | :--- |
| 1 | [acquisition-channel-advisor](./06-product-management-and-strategy/acquisition-channel-advisor/SKILL.md) | Evaluate acquisition channels using unit economics, customer quality, and scalability. Use when deciding whether to scale, test, or kill a growth channel. |
| 2 | [altitude-horizon-framework](./06-product-management-and-strategy/altitude-horizon-framework/SKILL.md) | Understand the PM-to-Director transition through altitude and horizon thinking. Use when diagnosing scope, time-horizon, or leadership-level gaps. |
| 3 | [ansoff-matrix](./06-product-management-and-strategy/ansoff-matrix/SKILL.md) | Map evidence-backed growth options across the Ansoff Matrix with risk-rated sequencing. Use when the question is where the next tranche of growth comes from, and at what risk. |
| 4 | [automation](./06-product-management-and-strategy/automation/SKILL.md) | Interactive guide to design and create a scheduled background automation. Use this skill when the user wants to create an automated or recurring scheduled task (e.g. "summarize my emails every morning", "every Monday send me a to-do list"). Also triggered by the /automation slash command. |
| 5 | [battle-card-builder](./06-product-management-and-strategy/battle-card-builder/SKILL.md) | Research and draft a competitive battle card from public evidence — every claim labeled and sourced. Use when a rep needs a field-action card, not a research report. |
| 6 | [business-health-diagnostic](./06-product-management-and-strategy/business-health-diagnostic/SKILL.md) | Diagnose SaaS business health across growth, retention, efficiency, and capital. Use when preparing a business review or prioritizing urgent fixes. |
| 7 | [company-intel](./06-product-management-and-strategy/company-intel/SKILL.md) | Research a company, industry, or competitor set using web search and seven analytical lenses. Use when you need structured intel that feeds downstream PM skills. |
| 8 | [company-research](./06-product-management-and-strategy/company-research/SKILL.md) | Create a company research brief with executive quotes, product strategy, and org context. Use when preparing for interviews, competitive analysis, partnerships, or market-entry work. |
| 9 | [competitive-analysis-process](./06-product-management-and-strategy/competitive-analysis-process/SKILL.md) | Orchestrate a complete competitive analysis across six steps, from landscape to strategic direction. Use when you need the full picture, not a single scan or card. |
| 10 | [competitive-intel-watch](./06-product-management-and-strategy/competitive-intel-watch/SKILL.md) | Scheduled delta monitoring against a prior competitive snapshot. Use when tracking competitors on a cadence: material shifts only, cited evidence, battle-card update flags, runs unattended. |
| 11 | [competitive-research-snapshot](./06-product-management-and-strategy/competitive-research-snapshot/SKILL.md) | Research a competitive landscape with cited snapshots, a comparison matrix, and so-what implications. Use when a product decision needs competitive grounding, not a market report. |
| 12 | [customer-journey-map](./06-product-management-and-strategy/customer-journey-map/SKILL.md) | Create a customer journey map across stages, touchpoints, actions, emotions, and metrics. Use when diagnosing a broken experience or aligning a team on the full customer flow. |
| 13 | [customer-journey-mapping-workshop](./06-product-management-and-strategy/customer-journey-mapping-workshop/SKILL.md) | Run a customer journey mapping workshop with adaptive questions and outputs. Use when you need to map stages, actions, emotions, pain points, and opportunities for a persona and scenario. |
| 14 | [derisk-measurement-advisor](./06-product-management-and-strategy/derisk-measurement-advisor/SKILL.md) | Identify what to measure, test, or track to de-risk a product or AI idea. Use when stress-testing an idea across internal (DUFV) and external (PESTEL) dimensions. |
| 15 | [director-readiness-advisor](./06-product-management-and-strategy/director-readiness-advisor/SKILL.md) | Guide the PM-to-Director transition across preparing, interviewing, landing, and recalibrating. Use when leadership scope is changing and you need practical coaching. |
| 16 | [discovery-interview-prep](./06-product-management-and-strategy/discovery-interview-prep/SKILL.md) | Plan customer discovery interviews with the right goal, segment, constraints, and method. Use when preparing interviews for problem validation, churn research, or new product ideas. |
| 17 | [discovery-process](./06-product-management-and-strategy/discovery-process/SKILL.md) | Run a full discovery cycle from problem hypothesis to validated solution. Use when a team needs a structured path through framing, interviews, synthesis, and experiments. |
| 18 | [eol-checklist](./06-product-management-and-strategy/eol-checklist/SKILL.md) | Build a phase-gated EOL checklist sized to the sunset, with a named owner on every item. Use when the decision to retire is made and you need the operational plan. |
| 19 | [eol-internal-enablement](./06-product-management-and-strategy/eol-internal-enablement/SKILL.md) | Build the support FAQ, sales talking points, and objection handling teams need before an EOL announcement. Use when customer-facing teams must be ready before customers hear. |
| 20 | [eol-message](./06-product-management-and-strategy/eol-message/SKILL.md) | Write a right-sized EOL announcement — brief notice through full phased comms — with rationale, customer impact, and next steps. Use when retiring a product, feature, or plan. |
| 21 | [eol-process](./06-product-management-and-strategy/eol-process/SKILL.md) | Run a product sunset end to end — decide, align, plan, prepare, announce, close. Use when you need the whole EOL process, not just one artifact. |
| 22 | [eol-readiness-advisor](./06-product-management-and-strategy/eol-readiness-advisor/SKILL.md) | Run a go/no-go assessment for retiring a product or feature, then right-size the effort. Use when someone says \"we should probably kill this\" and nobody has made the call. |
| 23 | [eol-stakeholder-sequence](./06-product-management-and-strategy/eol-stakeholder-sequence/SKILL.md) | Plan who to talk to about a sunset, in what order, and what each conversation must cover. Use when an EOL decision is made and you want the landmines found before the announcement. |
| 24 | [epic-breakdown-advisor](./06-product-management-and-strategy/epic-breakdown-advisor/SKILL.md) | Break down epics into user stories with Humanizing Work split patterns. Use when a backlog item is too large to estimate, sequence, or deliver safely. |
| 25 | [epic-hypothesis](./06-product-management-and-strategy/epic-hypothesis/SKILL.md) | Frame an epic as a testable hypothesis with target user, expected outcome, and validation method. Use when defining a major initiative before roadmap, discovery, or delivery planning. |
| 26 | [executive-onboarding-playbook](./06-product-management-and-strategy/executive-onboarding-playbook/SKILL.md) | Plan a VP or CPO 30-60-90 day diagnostic onboarding path. Use when entering a new executive product role and avoiding premature change. |
| 27 | [feature-investment-advisor](./06-product-management-and-strategy/feature-investment-advisor/SKILL.md) | Evaluate feature investments using revenue impact, cost structure, ROI, and strategy. Use when deciding whether a feature deserves investment. |
| 28 | [finance-based-pricing-advisor](./06-product-management-and-strategy/finance-based-pricing-advisor/SKILL.md) | Evaluate pricing changes using ARPU, conversion, churn risk, NRR, and payback. Use when deciding whether a pricing move should ship. |
| 29 | [finance-metrics-quickref](./06-product-management-and-strategy/finance-metrics-quickref/SKILL.md) | Look up SaaS finance metrics, formulas, and benchmarks fast. Use when you need a quick metric definition, formula, or benchmark during analysis. |
| 30 | [incoming-request-advisor](./06-product-management-and-strategy/incoming-request-advisor/SKILL.md) | Decode an incoming message into a structured breakdown separating the literal ask from the job-to-be-done. Use when a loaded Slack ping, email, mandate, or escalation needs a reply. |
| 31 | [intel-discipline-advisor](./06-product-management-and-strategy/intel-discipline-advisor/SKILL.md) | Triage a competitive or market question into the right intelligence disciplines, cadence, and executing skill. Use when you know something needs researching but not which channel to run. |
| 32 | [intelligence-collection-disciplines](./06-product-management-and-strategy/intelligence-collection-disciplines/SKILL.md) | Run competitive research like an intelligence agency: eight collection disciplines (OSINT to MASINT), signal-to-inference chains, and fusion. Use when one-source research isn't enough. |
| 33 | [jobs-to-be-done](./06-product-management-and-strategy/jobs-to-be-done/SKILL.md) | Uncover customer jobs, pains, and gains in a structured JTBD format. Use when clarifying unmet needs, repositioning a product, or improving discovery and messaging. |
| 34 | [lean-ux-canvas](./06-product-management-and-strategy/lean-ux-canvas/SKILL.md) | Guide teams through Lean UX Canvas v2. Use when framing a business problem, surfacing assumptions, and defining what to learn next. |
| 35 | [lifecycle-play-advisor](./06-product-management-and-strategy/lifecycle-play-advisor/SKILL.md) | Diagnose where a product sits in its lifecycle and which play fits — extend, replace, or retire. Use when a product is fading and you need the call, not just the worry. |
| 36 | [market-landscape-scan](./06-product-management-and-strategy/market-landscape-scan/SKILL.md) | Map a market's segments, players, substitutes, and whitespace with cited evidence. Use when entering or re-evaluating a market before sizing, positioning, or picking competitors to study. |
| 37 | [opportunity-solution-tree](./06-product-management-and-strategy/opportunity-solution-tree/SKILL.md) | Build an Opportunity Solution Tree from outcomes to opportunities, solutions, and tests. Use when a stakeholder request needs problem framing before you decide what to build. |
| 38 | [organic-growth-advisor](./06-product-management-and-strategy/organic-growth-advisor/SKILL.md) | Identify which organic growth path to pursue — new segments, geographies, channels, or products. Use when diagnosing where a growth constraint lives and which McKinsey growth level to act on next. |
| 39 | [pestel-analysis](./06-product-management-and-strategy/pestel-analysis/SKILL.md) | Analyze political, economic, social, technological, environmental, and legal forces. Use when external market shifts could materially affect a product, roadmap, or strategy. |
| 40 | [pestel-delta-monitor](./06-product-management-and-strategy/pestel-delta-monitor/SKILL.md) | Quarterly re-scan of a prior PESTEL analysis. Use when checking which macro factors moved, which assumptions broke, and what's new — turning PESTEL from a workshop artifact into a radar. |
| 41 | [porters-five-forces](./06-product-management-and-strategy/porters-five-forces/SKILL.md) | Read an industry's structure through Porter's Five Forces with documented signals per rating, ending at the profit pool. Use when weighing market entry or when margins erode and nobody can say why. |
| 42 | [positioning-statement](./06-product-management-and-strategy/positioning-statement/SKILL.md) | Create a Geoffrey Moore-style positioning statement. Use when clarifying who you serve, what problem you solve, your category, and why you're different from alternatives. |
| 43 | [positioning-workshop](./06-product-management-and-strategy/positioning-workshop/SKILL.md) | Run a positioning workshop that surfaces target customer, unmet need, category, benefits, and differentiation. Use when your product messaging feels fuzzy, generic, or misaligned. |
| 44 | [prd-development](./06-product-management-and-strategy/prd-development/SKILL.md) | Build a structured PRD that connects problem, users, solution, and success criteria. Use when turning discovery notes into an engineering-ready document for a major initiative. |
| 45 | [press-release](./06-product-management-and-strategy/press-release/SKILL.md) | Write an Amazon-style press release that defines customer value before building. Use when aligning stakeholders on a new product, feature, or strategic bet. |
| 46 | [pricing-packaging-tracker](./06-product-management-and-strategy/pricing-packaging-tracker/SKILL.md) | Track competitor pricing and packaging as a diffable time series. Use when monitoring tiers, gates, limits, and price moves on a monthly or quarterly cadence. |
| 47 | [prioritization-advisor](./06-product-management-and-strategy/prioritization-advisor/SKILL.md) | Choose a prioritization framework based on stage, team context, and stakeholder needs. Use when deciding between RICE, ICE, value/effort, or another scoring approach. |
| 48 | [problem-framing-canvas](./06-product-management-and-strategy/problem-framing-canvas/SKILL.md) | Guide teams through MITRE's Problem Framing Canvas. Use when you need a clearer problem statement before jumping to solutions. |
| 49 | [problem-statement](./06-product-management-and-strategy/problem-statement/SKILL.md) | Write a user-centered problem statement with who is blocked, what they are trying to do, why it matters, and how it feels. Use when framing discovery, prioritization, or a PRD. |
| 50 | [product-lifecycle-plays](./06-product-management-and-strategy/product-lifecycle-plays/SKILL.md) | Map a product's lifecycle stage and choose between extension, replacement, and retirement plays. Use when a product is maturing or declining and the next move isn't obvious. |
| 51 | [product-sense-interview-answer](./06-product-management-and-strategy/product-sense-interview-answer/SKILL.md) | Structure a spoken PM product-sense answer with assumptions, segmentation, pain-point prioritization, and MVP tradeoffs. Use when practicing design, improve, or build-next interview questions. |
| 52 | [product-strategy-session](./06-product-management-and-strategy/product-strategy-session/SKILL.md) | Run an end-to-end product strategy session across positioning, discovery, and roadmap planning. Use when a team needs validated direction before committing to execution. |
| 53 | [proto-persona](./06-product-management-and-strategy/proto-persona/SKILL.md) | Create a proto-persona from current research, market signals, and team knowledge. Use when you need a working customer profile before deeper validation. |
| 54 | [recommendation-canvas](./06-product-management-and-strategy/recommendation-canvas/SKILL.md) | Evaluate an AI product idea across outcomes, hypotheses, risks, and positioning. Use when deciding whether an AI solution deserves investment or recommendation. |
| 55 | [roadmap-planning](./06-product-management-and-strategy/roadmap-planning/SKILL.md) | Plan a strategic roadmap across prioritization, epic definition, stakeholder alignment, and sequencing. Use when turning strategy into a release plan that teams can execute. |
| 56 | [saas-economics-efficiency-metrics](./06-product-management-and-strategy/saas-economics-efficiency-metrics/SKILL.md) | Evaluate SaaS unit economics and capital efficiency. Use when deciding whether the business can scale efficiently or needs correction. |
| 57 | [saas-revenue-growth-metrics](./06-product-management-and-strategy/saas-revenue-growth-metrics/SKILL.md) | Calculate SaaS revenue, retention, and growth metrics. Use when diagnosing momentum, churn, expansion, or product-market-fit signals. |
| 58 | [stakeholder-engagement-advisor](./06-product-management-and-strategy/stakeholder-engagement-advisor/SKILL.md) | Plan engagement for a specific stakeholder. Use when preparing an outreach, navigating resistance, or aligning a critical relationship before a key milestone. |
| 59 | [stakeholder-identification](./06-product-management-and-strategy/stakeholder-identification/SKILL.md) | Map every stakeholder before engaging anyone. Use when launching an initiative, scoping discovery, or building an engagement plan from scratch. |
| 60 | [stakeholder-mapping](./06-product-management-and-strategy/stakeholder-mapping/SKILL.md) | Prioritize stakeholders using two complementary grids. Use when setting engagement strategy and surfacing whose voice needs elevating after stakeholder identification. |
| 61 | [storyboard](./06-product-management-and-strategy/storyboard/SKILL.md) | Create a six-frame storyboard that shows a user's journey from problem to solution. Use when you need a fast narrative for alignment, concept reviews, or demos. |
| 62 | [swot-analysis](./06-product-management-and-strategy/swot-analysis/SKILL.md) | Build an evidence-cited SWOT of one company — yours or a competitor's — from public sources, ending with the S-O/W-T crossings. Use for strategy reviews, board prep, or competitor depth. |
| 63 | [tam-sam-som-calculator](./06-product-management-and-strategy/tam-sam-som-calculator/SKILL.md) | Calculate TAM, SAM, and SOM with explicit assumptions, methods, and caveats. Use when sizing a market for a product idea, business case, or executive review. |
| 64 | [user-story](./06-product-management-and-strategy/user-story/SKILL.md) | Create user stories with Mike Cohn format and Gherkin acceptance criteria. Use when turning user needs into development-ready work with clear outcomes and testable conditions. |
| 65 | [user-story-mapping](./06-product-management-and-strategy/user-story-mapping/SKILL.md) | Create a user story map that lays out activities, steps, tasks, and release slices. Use when planning a workflow, backlog, or MVP around the user journey. |
| 66 | [user-story-mapping-workshop](./06-product-management-and-strategy/user-story-mapping-workshop/SKILL.md) | Run a user story mapping workshop with adaptive questions and a structured map output. Use when you need backbone activities, tasks, and release slices for a workflow. |
| 67 | [user-story-splitting](./06-product-management-and-strategy/user-story-splitting/SKILL.md) | Break a large story or epic into smaller deliverable stories using proven split patterns. Use when backlog items are too big for estimation, sequencing, or independent release. |
| 68 | [voice-of-customer-miner](./06-product-management-and-strategy/voice-of-customer-miner/SKILL.md) | Mine public reviews, app stores, and forums for unmet needs, competitor weaknesses, and switching triggers — with quoted evidence. Use when you want customer voice without waiting on interviews. |
| 69 | [vp-cpo-readiness-advisor](./06-product-management-and-strategy/vp-cpo-readiness-advisor/SKILL.md) | Guide the transition to VP or CPO across preparing, interviewing, landing, and recalibrating. Use when executive product scope is changing fast. |
| 70 | [workshop-facilitation](./06-product-management-and-strategy/workshop-facilitation/SKILL.md) | Facilitate workshop sessions in a one-step, multi-turn flow. Use when an interactive skill needs consistent pacing, options, and progress tracking. |

---

### [Antigravity, Swarms & Orchestration Frameworks](./07-antigravity-and-agent-frameworks) (25 skills)

| No | Nama Skill | Deskripsi |
| :---: | :--- | :--- |
| 1 | [agy-customizations](./07-antigravity-and-agent-frameworks/agy-customizations/SKILL.md) | >- |
| 2 | [antigravity_guide](./07-antigravity-and-agent-frameworks/antigravity_guide/SKILL.md) | Provides a comprehensive guide, quick reference, and sitemap for Google Antigravity (AGY), including the Antigravity CLI (agy), Antigravity 2.0, Antigravity IDE, Python SDK, slash commands, keybindings, and customizations (skills, rules, MCP, sidecars). Activate this skill when the user asks questions about how to use, configure, or customize Antigravity, AGY, the agy CLI, the Antigravity IDE, or Antigravity 2.0. |
| 3 | [autonomous-investigation](./07-antigravity-and-agent-frameworks/autonomous-investigation/SKILL.md) | The protocol behind every investigation skill. Use when AI research must proceed without you: search-plan gate, Fact/Inference/Assumption labels, confidence stacking, diffable outputs. |
| 4 | [context-engineering-advisor](./07-antigravity-and-agent-frameworks/context-engineering-advisor/SKILL.md) | Diagnose context stuffing vs. context engineering. Use when an AI workflow feels bloated, brittle, or hard to steer reliably. |
| 5 | [find-skills](./07-antigravity-and-agent-frameworks/find-skills/SKILL.md) | Helps users discover and install agent skills when they ask questions like "how do I do X", "find a skill for X", "is there a skill that can...", or express interest in extending capabilities. This skill should be used when the user is looking for functionality that might exist as an installable skill. |
| 6 | [finding-google-skills](./07-antigravity-and-agent-frameworks/finding-google-skills/SKILL.md) | >- |
| 7 | [migrate-agent-settings](./07-antigravity-and-agent-frameworks/migrate-agent-settings/SKILL.md) | Migrates the user's MCP servers, skills, slash commands, subagents, and instruction files from other coding agents (Claude Code, Codex, Cursor, Gemini CLI) into one new Antigravity plugin. Use when the user wants to bring over, import, or migrate their setup or config from another agent or tool. Don't use for installing Marketplace plugins or authoring a new plugin from scratch (use the plugin skill). |
| 8 | [migrate-workflows](./07-antigravity-and-agent-frameworks/migrate-workflows/SKILL.md) | Automatically migrate legacy workflows to modern skills across global and workspace configurations. Scans for existing workflows, creates target SKILL.md files, and safely archives old workflow files. |
| 9 | [native_swarm](./07-antigravity-and-agent-frameworks/native_swarm/SKILL.md) | >- |
| 10 | [pm-skill-creator](./07-antigravity-and-agent-frameworks/pm-skill-creator/SKILL.md) | Design a new PM skill through guided conversation. Use when you have raw content or an idea and want to shape it into a compliant skill. |
| 11 | [pol-probe](./07-antigravity-and-agent-frameworks/pol-probe/SKILL.md) | Define a Proof of Life probe to test a risky hypothesis cheaply. Use when you need harsh truth before building real product. |
| 12 | [pol-probe-advisor](./07-antigravity-and-agent-frameworks/pol-probe-advisor/SKILL.md) | Select the right Proof of Life (PoL) probe based on hypothesis, risk, and resources. Use this to match the validation method to the real learning goal, not tooling comfort. |
| 13 | [ponytail](./07-antigravity-and-agent-frameworks/ponytail/SKILL.md) | > |
| 14 | [ponytail-audit](./07-antigravity-and-agent-frameworks/ponytail-audit/SKILL.md) | > |
| 15 | [ponytail-debt](./07-antigravity-and-agent-frameworks/ponytail-debt/SKILL.md) | > |
| 16 | [ponytail-gain](./07-antigravity-and-agent-frameworks/ponytail-gain/SKILL.md) | > |
| 17 | [ponytail-help](./07-antigravity-and-agent-frameworks/ponytail-help/SKILL.md) | > |
| 18 | [ponytail-review](./07-antigravity-and-agent-frameworks/ponytail-review/SKILL.md) | > |
| 19 | [retrieving-developer-knowledge](./07-antigravity-and-agent-frameworks/retrieving-developer-knowledge/SKILL.md) | >- |
| 20 | [run-workflow](./07-antigravity-and-agent-frameworks/run-workflow/SKILL.md) | >- |
| 21 | [skill-authoring-workflow](./07-antigravity-and-agent-frameworks/skill-authoring-workflow/SKILL.md) | Turn raw PM content into a compliant, publish-ready skill. Use when creating or updating a repo skill without breaking standards. |
| 22 | [swarm_monitor](./07-antigravity-and-agent-frameworks/swarm_monitor/SKILL.md) | >- |
| 23 | [swarm_narrator](./07-antigravity-and-agent-frameworks/swarm_narrator/SKILL.md) | >- |
| 24 | [swarm_pane](./07-antigravity-and-agent-frameworks/swarm_pane/SKILL.md) | >- |
| 25 | [the-fool](./07-antigravity-and-agent-frameworks/the-fool/SKILL.md) | Use when challenging ideas, plans, decisions, or proposals using structured critical reasoning. Invoke to play devil's advocate, run a pre-mortem, red team, or audit evidence and assumptions. |

---

---

## License

All rights reserved unless otherwise noted in this repository.

---

<p align="center">Maintained by <a href="https://github.com/aryarifki">Arya Rifki</a> · <a href="https://avenia.my.id">avenia.my.id</a></p>
