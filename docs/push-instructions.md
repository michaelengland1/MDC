# Push Instructions

This repository is intended to be published at:

- `https://github.com/michaelengland1/MDC`

## When Git is available

Run these commands from the repository root:

```powershell
cd "C:\Users\micha\Master Dashboard Builder"
git init
git add .
git commit -m "Initial Master Dashboard Creator structure"
git remote add origin https://github.com/michaelengland1/MDC.git
git branch -M main
git push -u origin main
```

If you already have a remote configured, use:

```powershell
git remote set-url origin https://github.com/michaelengland1/MDC.git
git push -u origin main
```

## Notes

- Install Git if not available.
- Use a GitHub personal access token if prompted for credentials.
