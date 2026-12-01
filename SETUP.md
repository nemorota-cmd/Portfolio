# Put the site online with GitHub Pages (free, about 15 minutes, once)

Your site will be at `https://YOUR-USERNAME.github.io/nemo-rota-website/`, and later on your own domain if you want.
You keep editing with **admin.html** on your computer, then send the changes with GitHub Desktop. The site updates by itself in about a minute.

---

## 1. Send the folder to GitHub (with GitHub Desktop)
1. Install **GitHub Desktop** (desktop.github.com) and sign in with your GitHub account.
2. *File → Add Local Repository…* → choose this folder (`nemo-rota-website`).
   When it says "this directory does not appear to be a Git repository", click **create a repository**, keep the name `nemo-rota-website`, and click **Create Repository**.
3. Click **Publish repository** (top bar).
   **Uncheck "Keep this code private"**, because GitHub Pages is free only for public repositories (private needs a paid GitHub Pro plan). Click **Publish**.
   The first upload takes a few minutes (about 220 MB).

## 2. Turn on GitHub Pages
1. On github.com, open your repository `nemo-rota-website` → **Settings** → **Pages** (left menu).
2. Under **Build and deployment** → *Source*: **Deploy from a branch**.
3. Branch: **main**, folder: **/ (root)**, then **Save**.
4. Wait 1–2 minutes and refresh that page. It shows your address: `https://YOUR-USERNAME.github.io/nemo-rota-website/`.

## 3. Update the site later
1. Edit with **admin.html** in Chrome as usual and click **Save**.
2. Open **GitHub Desktop**: your changes are listed. Write a short summary (e.g. "new project") → **Commit to main** → **Push origin**.
3. The site updates in about a minute. Do a hard refresh (Cmd+Shift+R) to see it.

## 4. Your own domain (optional)
1. Buy a domain (OVH, Namecheap, Gandi, Google Domains…), e.g. `nemorota.com`.
2. GitHub → repository → **Settings → Pages → Custom domain**: type `nemorota.com` → **Save**.
3. At your domain provider, add these DNS records:
   - 4 **A** records for `@` → `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
   - 1 **CNAME** record for `www` → `YOUR-USERNAME.github.io`
4. Wait for the check to turn green (from minutes to a few hours), then tick **Enforce HTTPS**.

---

### Good to know
- **Video size:** GitHub refuses single files over 100 MB. Keep videos light (use `tools/prepare-media.sh`), and put long films on Vimeo and paste the link.
- **The `admin/` folder** (the online admin) needs Netlify to log in, so it won't work on GitHub Pages. Keep using **admin.html** on your computer. It does everything the online one does.
- **Vimeo films** play once the video's privacy is set to *Embed: Anywhere* on Vimeo.
- **Undo:** in GitHub Desktop → *History*, right-click a change → *Revert changes in commit* → **Push origin**.
