# Némo Rota — website

## Edit the site on your computer: admin.html
1. Open **admin.html** in **Google Chrome** (or Edge or Arc. Safari can't edit folders).
2. **Open website folder** → choose this folder → **Allow**.
3. Edit, then **Save** (Cmd+S). Open `index.html` (or refresh it) to see the result.

In the **About & Contact** tab you can also:
- **Filters**: rename the Work page categories, use **+ Add filter** for a new one (e.g. Photography) or ✕ to remove one, then tick it on the projects.
- **Font**: pick one from the list or type any Google Font name (fonts.google.com). Helvetica Neue, Arial and Times work offline; Google Fonts need internet.
- **Text size**: make the text and the big titles bigger or smaller.

Each save keeps the previous version in `content/.previous/`. To undo, copy those 3 files back into `content/`.
Videos are copied without compression, so export them as H.264 .mp4 and keep them light. ProRes/HEVC files are refused.

## Put it online + edit from anywhere (later)
Follow [SETUP.md](SETUP.md). You can keep using admin.html after that: save, then **Commit + Push** in GitHub Desktop, and the site updates. The online admin (`yoursite.com/admin`) edits the same files, so you can use either.


```
index.html            the site (design + code)
admin.html            the admin on your computer (open in Chrome)
admin/                the online admin (yoursite.com/admin), powered by Decap CMS
content/              ALL the content, edited by the admin
  projects.json         projects, their media and credits (order = order on the site)
  site.json             About & Contact
  trash.json            Trash page
media/                images and videos (uploads from the admin go to media/uploads/)
build.js              turns content/*.json into content.js (Netlify runs it on every change)
netlify.toml          hosting settings
tools/prepare-media.sh  compress a folder of media on your Mac before uploading
```

## Preview on your computer
Double-click `index.html`. (admin.html updates it on every save. If you edit the JSON files by hand, run `node build.js` first.)

## Compress media before uploading (optional)
Needs ffmpeg (`brew install ffmpeg`, once).
```
./tools/prepare-media.sh "/path/to/project folder" project-name
./tools/prepare-media.sh ~/Downloads/DN8 nike-dn8 290725_DN8_FULL_4x5.mov   # 3rd argument = full film with sound
```
This writes small .webp images and .mp4 loops (with posters) into `media/project-name/`. You can then pick them in the admin's media library, or upload them there.

## Edit by hand (optional)
The files in `content/` are plain text (JSON). You can edit them in any text editor, then commit and push with GitHub Desktop. Netlify rebuilds the site by itself.
