## ⚠️ This repository has moved

The official image is now **[`maxhrms/maxhrms-hr`](https://hub.docker.com/r/maxhrms/maxhrms-hr)**.

This mirror still receives every stable release, so existing `docker pull maxhrms/maxhrms` deployments keep working — nothing breaks today. But new tags, documentation and support all target `maxhrms/maxhrms-hr` first.

**To switch,** change the image name in your compose file or deployment:

```diff
- image: maxhrms/maxhrms:latest
+ image: maxhrms/maxhrms-hr:latest
```

Both names are built from the same commit and are byte-identical. The examples below use the new name.

> **Following an older guide?** The instruction to run `maxhrms/maxhrms:1.4` with `manage.py runserver` is obsolete — it pins a January 2026 image and uses Django's development server, which is not suitable for production. Use the Docker Compose setup below.
