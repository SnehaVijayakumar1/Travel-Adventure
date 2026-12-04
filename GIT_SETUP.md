# Git version control (Exp 10 / final project)

This folder contains the `main` branch and a feature branch named `exp6-10-travel-upgrade` in its Git history. The original project files are included, then the additions are committed on the feature branch. The SQLite database and uploads are excluded from Git.

To connect it to your own GitHub account:

1. Create a new **empty** GitHub repository (do not add README or license).
2. Open PowerShell in this project folder and run:

   ```powershell
   git remote add origin https://github.com/YOUR-NAME/YOUR-REPOSITORY.git
   git push -u origin main
   git push -u origin exp6-10-travel-upgrade
   ```

3. Replace the example URL with the HTTPS URL shown by GitHub. The project cannot be pushed to an account until you provide a repository URL and authenticate with GitHub.

To continue working on the upgrade branch: `git switch exp6-10-travel-upgrade`. To switch back: `git switch main`.
