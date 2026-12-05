# Submission checklist

- [ ] `docker compose up --build -d` starts all containers
- [ ] `make smoke` passes and proves an end-to-end job
- [ ] `pytest -q` passes
- [ ] CI workflow succeeds on GitHub
- [ ] Trivy scan reviewed; findings documented
- [ ] SBOM artifact generated and downloaded
- [ ] Gitleaks reports no real secrets
- [ ] Helm templates render (`helm template queueforge helm/queueforge` )
- [ ] Kubernetes deployment tested on a local cluster, with DB/Redis configured
- [ ] Argo CD repository URL updated and sync tested
- [ ] OpenTofu plan reviewed (`tofu init && tofu plan -var-file=dev.tfvars`)
- [ ] Ansible playbook tested (`ansible-playbook -i ansible/inventory.ini ansible/site.yml`)
- [ ] Backup and restore actually tested
- [ ] Grafana dashboard created/imported and screenshot captured
- [ ] SLI/SLO target and measurement documented
- [ ] AI usage reviewed; student can explain each important file
- [ ] `.env` and all real credentials excluded from Git
