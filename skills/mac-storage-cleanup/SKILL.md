---
name: mac-storage-cleanup
description: Audit local macOS disk usage, recommend cleanup candidates, and remove items the user explicitly selects. Use when a Mac is low on space, an uninstalled app left files behind, or the user wants to verify how much disk space a cleanup freed. 適用於 Mac 空間不足、找出可清資料、檢查 App 殘留，或清完回報可用空間。
license: MIT
metadata:
  version: "1.0.0"
---

# Mac Storage Cleanup

## Match the request

- An audit or request for recommendations is read-only. For cleanup, use the exact items the user selected and carry forward their exclusions. A request to remove one cache or version does not authorize deleting its parent directory or other versions.
- Honor protected folders even if a candidate points into them through a symbolic link. Use sizes, paths, package metadata, and local verification records to classify files. Keep the audit local and avoid opening credentials, browser session data, chats, and private media.
- On systems other than macOS, explain that these paths and procedures are macOS-specific.

## Measure, recommend, and verify

1. Use `df -k /System/Volumes/Data` where that volume exists, or identify the filesystem containing the target with `df -k`. Use `du -x -k` on likely candidates and limit the depth first. Report inaccessible locations as unmeasured. Avoid counting a folder and its children twice. Use allocated size for sparse files such as Docker's virtual disk. State units consistently when comparing against Finder.
2. For each worthwhile candidate, report what it is, how much it occupies, and whether it will be recreated, re-downloaded, or lost. Separate rebuildable data from worktrees, originals, backups, databases, and test evidence. Use current measurements and retain potentially unique data if its purpose is unclear.
3. Before an authorized cleanup, verify the resolved path and check whether a running process, package, or project uses it. Prefer the tool's own targeted cleanup or uninstall method. Skip ambiguous or in-use targets and proceed with the other authorized items.
4. Verify the selected items were removed and the relevant protected items are still present. Measure the same filesystem again. Report the change in available disk space separately from the original size of the selected items. If Docker or APFS releases space asynchronously, recheck once after it settles.

## Identify candidates by category

| Category | What to verify |
| --- | --- |
| Browser caches | Target web and code caches in the selected profiles. Keep cookies, site data, sessions, history, and bookmarks. |
| Package and model caches | Separate downloaded packages and build caches from installed tools, virtual environments, and project dependencies. Check active package runners and identify model caches by exact model and version. Note what will need to download again. |
| Project build files and app leftovers | Check Git status, tracked files, nested repositories, and what build directories contain. Keep worktrees, uncommitted changes, logs needed for diagnosis, final packages, project data, and backups. After uninstalling an app, distinguish updater caches and old installers from local databases and settings. |
| Docker Desktop | Confirm the Docker context is local. Use `docker system df -v` to inspect images, containers, volumes, and build cache. If Docker is stopped, report what can be measured without starting it. Explain that starting it may restart containers before asking for approval to do so. Remove only the selected images after checking their IDs and references from running and stopped containers. Keep volumes and containers by default. |
| Android Emulator | Check the SDK location, the configured virtual devices and their system images, and running emulator processes. System images and the emulator package can be uninstalled separately. Keep SDK platforms, platform-tools, and build-tools unless specifically requested. |
| Playwright | Match the installed browser revisions against current package metadata, project lockfiles, and open processes. A stale cache registration or lower revision number alone does not establish that a browser is unused. Treat MCP browser profiles as session data and Playwright Go driver versions separately. |
| Old test batches and traces | Compare local test artifacts with task status, verification notes, and final reports. Prefer removing rebuildable test app copies while retaining logs. Treat an old trace as replaceable only when the same case and browser have a verified final result. Keep release backups, final evidence, and unique diagnostic records. |
