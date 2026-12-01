# Online admin — nemorota.art/admin (once, about 10 minutes)

The site is hosted on **Vercel** from the GitHub repository **nemorota-cmd/Portfolio**.
The online admin lets you edit from anywhere: log in with GitHub, edit, **Publish**, and the site updates in 1–2 minutes.

## 1. Create the GitHub login app
1. github.com → your avatar → **Settings** → **Developer settings** (bottom left) → **OAuth Apps** → **New OAuth App**.
2. Fill in:
   - **Application name**: `Nemo Rota admin`
   - **Homepage URL**: `https://www.nemorota.art`
   - **Authorization callback URL**: `https://www.nemorota.art/api/callback`
     (if nemorota.art isn't working yet, use your `…vercel.app` address instead, and change it later)
3. **Register application**. Copy the **Client ID**.
4. Click **Generate a new client secret** and copy it (it's only shown once).

## 2. Give the two codes to Vercel
1. vercel.com → project **portfolio** → **Settings** → **Environment Variables**.
2. Add **GITHUB_CLIENT_ID** = the Client ID → Save.
3. Add **GITHUB_CLIENT_SECRET** = the secret → Save.
4. **Deployments** → on the latest one, **⋯ → Redeploy**.

## 3. Use it
Go to **https://www.nemorota.art/admin** → **Login with GitHub** → edit → **Publish → Publish now**.
The site updates by itself 1–2 minutes later (refresh with Cmd+Shift+R).

---

## Using both admins (online + admin.html on your Mac)
They edit the same files. The online admin saves straight to GitHub, so your Mac folder is behind after an online edit.
- **Before editing on your Mac**: open GitHub Desktop → **Fetch origin → Pull origin**.
- **After editing on your Mac** (admin.html → Save): GitHub Desktop → **Commit to main → Push origin**.

## Good to know
- Videos: keep them light (H.264 .mp4, ideally under 30 MB; GitHub refuses files over 100 MB). Long films → Vimeo link.
- Images can be uploaded at full size.
- Undo anything: GitHub Desktop → History → right-click → Revert Changes in Commit → Push origin.
