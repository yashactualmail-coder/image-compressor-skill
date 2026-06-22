# Media Compressor Skill

A modular, portable agent skill for scanning and compressing raster images and vector assets within any workspace. Designed to work with agentic platforms supporting the Agent Skills open standard.

## 🚀 Capabilities

* **Automated Scan**: Automatically scans the workspace for raster images (`.png`, `.jpg`, `.jpeg`, `.webp`, `.gif`) and vector assets (`.svg`).
* **Original Backup**: Safely backs up all original assets to `.media-backup/` in the workspace root, preserving the file directory structure.
* **Compression Engine**: Replaces originals in-place with optimized versions compressed via `ffmpeg` (for raster files) and `svgo` (for SVGs).
* **Paginated Output**: Lists optimized files sorted by original size in groups of 20 to keep the chat interface clean and context window small.

---

## 📦 Installation

Install this skill into your workspace customizations root:

```bash
npx skills add yashactualmail-coder/image-compressor-skill/media-compressor
```

---

## 🛠️ Usage

Trigger the skill using the following commands:

* **/compress-media**: Scans the workspace, backs up originals, performs compression, and outputs the top 20 largest compressed files.
* **/compress-media next**: Displays the next 20 compressed files from the pagination state.
