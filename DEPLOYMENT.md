# Deploy this travel app to Render

The included `render.yaml` describes a Render web service and a persistent disk for profile photos. It is configured for a paid Starter web service because Render's free web service does not keep local files between deploys. The project is prepared for deployment; it is not published until you create a Render service and provide a PostgreSQL `DATABASE_URL`.

1. Create a PostgreSQL database with your hosting provider and copy its internal connection URL.
2. Push this project to a GitHub repository (see `GIT_SETUP.md`).
3. In Render, create a Blueprint from that repository and apply `render.yaml`.
4. When prompted for `DATABASE_URL`, paste the provider's PostgreSQL internal URL. Render generates `DJANGO_SECRET_KEY`.
5. After deploy, create an administrator from Render's Shell with `python manage.py createsuperuser`.
6. Open the Render service URL, register a normal user, and try a test booking and profile-photo upload.

Static files are collected by `build.sh`; WhiteNoise serves them. Uploaded profile photos are stored under `/var/data/media` on the persistent disk. `DEBUG` is disabled by the deployment config. Never commit real secrets, database files, or uploaded photos.

For a low-cost demo, deploy without the disk and use remote object storage for uploads. The provided blueprint uses persistent storage to keep photos across deployments.
