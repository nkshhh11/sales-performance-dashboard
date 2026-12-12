# Push the Complete Project to GitHub (Windows / VS Code)

Repository: https://github.com/nkshhh11/sales-performance-dashboard

The repository currently has its README, HCL SRS Markdown, checklist and upload helper committed. The complete source tree and binary deliverables are inside the project ZIP.

## Recommended method
1. Download and extract the complete HCL project ZIP.
2. Open the extracted `sales-performance-dashboard` folder in VS Code.
3. Ensure Git for Windows is installed and GitHub authentication is configured.
4. Open PowerShell in that folder and run:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\PUSH_TO_GITHUB.ps1
```

The script clones the existing GitHub repository into a sibling folder, copies the project files, commits the changes and pushes to `main`. Local database and cache files are ignored by `.gitignore`.

## Manual method
```powershell
git clone https://github.com/nkshhh11/sales-performance-dashboard.git
# Copy extracted project contents into the cloned repository folder; keep its .git folder.
cd sales-performance-dashboard
git add -A
git commit -m "Add complete Sales Performance Dashboard and HCL submission artefacts"
git push origin main
```

If Git requests identity, configure it using `git config --global user.name` and `git config --global user.email`. Do not place credentials or tokens in project files.

The native Power BI `.pbix` and demo video still need to be produced separately if HCL requires them.
