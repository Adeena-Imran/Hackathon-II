# Phase-IV: Local Kubernetes Deployment (Minikube, Helm, AI DevOps)

## Overview

Phase-IV deploys the existing Phase-III Todo Chatbot (frontend + backend) to a local Kubernetes cluster using Minikube and Helm Charts, following a strict Agentic Dev Stack workflow.

## Objective

Infrastructure validation through containerization and Kubernetes orchestration, demonstrating AI-ops capabilities with zero manual YAML creation.

## Structure

```
Phase-IV/
├── dockerfiles/          # AI-generated Dockerfiles for frontend and backend
├── helm-charts/          # AI-generated Helm charts for Kubernetes deployment
│   ├── backend/         # Backend Helm chart
│   └── frontend/        # Frontend Helm chart
├── docs/                # Deployment documentation and AI command logs
└── README.md           # This file
```

## Technology Stack

- **Docker Desktop**: Container image building and Minikube runtime
- **Minikube**: Local Kubernetes cluster
- **Helm 3.x**: Chart management and deployment
- **kubectl**: Kubernetes cluster interaction
- **Docker AI Agent (Gordon)**: AI-driven Dockerfile generation
- **kubectl-ai**: AI-driven Kubernetes operations
- **kagent**: AI-driven cluster health analysis

## Prerequisites

1. Docker Desktop installed and running (4GB RAM minimum)
2. Minikube installed (`minikube version`)
3. Helm 3.x installed (`helm version`)
4. kubectl installed (`kubectl version --client`)
5. AI agents installed:
   - Docker AI (Gordon)
   - kubectl-ai
   - kagent

## Known State

- Phase-III application has a known degraded state (LLM response issue)
- This is NOT a blocker for Phase-IV infrastructure validation
- Infrastructure validation is the primary goal

## Core Constraints

- **NO manual coding**: All infrastructure artifacts generated via AI agents
- **Spec-driven**: Follow Spec → Plan → Tasks → Implementation strictly
- **AI-ops first**: Use docker ai, kubectl-ai, and kagent for all operations

## Deployment Workflow

1. **Containerization**: Generate Dockerfiles via AI agents
2. **Image Building**: Build Docker images for frontend and backend
3. **Helm Chart Creation**: Generate Helm charts via AI agents
4. **Minikube Deployment**: Deploy to local Kubernetes cluster
5. **Service Exposure**: Expose frontend service locally
6. **Validation**: Verify pods reach Running state
7. **Scaling**: Test replica scaling capabilities
8. **Monitoring**: Use kagent for cluster health analysis

## Success Criteria

- ✅ Docker images build successfully (<5 minutes each)
- ✅ Helm charts pass `helm lint` validation
- ✅ All pods reach "Running" state (<2 minutes)
- ✅ Frontend accessible via local URL (HTTP 200)
- ✅ Scaling operations complete (<30 seconds)
- ✅ Zero manual YAML file creation (100% AI-generated)

## Out of Scope

- Cloud provider deployment (AWS, GCP, Azure)
- CI/CD pipeline setup
- Application-layer bug fixes
- Production hardening (security scanning, secrets management)
- Persistent volume configuration
- Ingress controller setup
- TLS/SSL configuration
- Monitoring infrastructure (Prometheus, Grafana)

## Documentation

- **Specification**: `specs/001-k8s-deployment/spec.md`
- **Plan**: `specs/001-k8s-deployment/plan.md` (to be generated)
- **Tasks**: `specs/001-k8s-deployment/tasks.md` (to be generated)

## Next Steps

1. Run `/sp.plan` to generate architectural plan
2. Run `/sp.tasks` to create implementation tasks
3. Run `/sp.implement` to execute deployment

## References

- Phase-III Application: `Phase-III/`
- Specification: `specs/001-k8s-deployment/spec.md`
- Prompt History: `history/prompts/001-k8s-deployment/`
