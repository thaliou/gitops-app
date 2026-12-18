# gitops-app — dépôt « app » (code + CI)

Ce dépôt contient **le code** de `demo-api` et **la CI Tekton**. Il ne contient aucun
manifeste de déploiement : ceux-ci vivent dans le dépôt `gitops-env`.

```
gitops-app/
├── app/                      # API Flask + tests pytest
├── Dockerfile                # image non-root
├── requirements.txt
└── tekton/
    ├── pipeline/             # synchronisé par ArgoCD dans le namespace "ci"
    │   ├── 00-serviceaccount.yaml
    │   ├── pipeline.yaml     # clone -> tests -> build-push -> update-env
    │   └── tasks/            # git-clone, run-tests, build-push (Kaniko), update-env-repo
    ├── runs/pipelinerun.yaml # lancement manuel : kubectl create -f ...
    └── triggers/             # optionnel : webhook GitHub (Tekton Triggers)
```

## Flux CI

1. `git-clone` récupère le code et produit le SHA court du commit.
2. `run-tests` lance `pytest`.
3. `build-push` construit l'image avec **Kaniko** et la pousse vers `kind-registry:5000/demo-api:<sha>`.
4. `update-env-repo` modifie `envs/dev/values.yaml` dans **gitops-env** et pousse un commit.

La CI **ne fait jamais** de `kubectl apply` : c'est ArgoCD qui déploie (principe pull du GitOps).
