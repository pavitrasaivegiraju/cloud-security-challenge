# Cloud Security Deployment Engineer Challenge (Scaffold)

This repository is a **starter scaffold** to help you complete the TEKsystems challenge quickly.
Replace all `TODO:` sections with your own analysis and wording, then push to your GitHub.

> ⚠️ Use your own words. This scaffold is for learning/acceleration only and respects the "limited AI assistance" note in the brief.

---

## Repository layout

```
cloud-security-challenge/
├─ README.md
├─ .gitignore
├─ part1/
│  ├─ Threat_Intel_Report.md
│  ├─ Incident_Response_Plan.md
│  └─ Network_Security_Measures.md
├─ part2/
│  ├─ Dockerfile
│  ├─ requirements.txt
│  ├─ app.py
│  ├─ Container_Security_Best_Practices.md
│  └─ k8s/
│     └─ secure-pod.yaml
├─ part3/
│  ├─ ansible/
│  │  ├─ hosts.ini
│  │  └─ site.yml
│  ├─ lambda/
│  │  ├─ lambda_function.py
│  │  ├─ requirements.txt
│  │  └─ tests/
│  │     └─ test_basic.py
│  └─ .github/
│     └─ workflows/
│        └─ ci-cd.yml
└─ screenshots/
   └─ .gitkeep
```

---

## Quick start

### Part 2 (Container)
```bash
# Build and run the container
cd part2
docker build -t demo-secure .
docker run -p 8080:8080 demo-secure

# (Optional) Kubernetes
kubectl apply -f k8s/secure-pod.yaml
kubectl get pods
kubectl describe pod secure-pod
```

### Part 3 (Ansible)
```bash
# Fill your VM IP/SSH info in part3/ansible/hosts.ini
ansible -i part3/ansible/hosts.ini -m ping web
ansible-playbook -i part3/ansible/hosts.ini part3/ansible/site.yml
```

### Part 3 (GitHub Actions → AWS Lambda)
1. Create a **Lambda** function in AWS (Python 3.12).
2. In your GitHub repo settings → **Secrets and variables → Actions**, add:
   - `AWS_ACCESS_KEY_ID`
   - `AWS_SECRET_ACCESS_KEY`
   - `AWS_REGION`
   - `LAMBDA_FUNCTION_NAME` (the name of your existing Lambda)
3. Push to `main` and watch the pipeline in **Actions**.

---

## Notes
- Add screenshots of successful runs to `screenshots/` and reference them in this README.
- If you choose Azure + Jenkins instead of GitHub Actions + Lambda, document the change here.
