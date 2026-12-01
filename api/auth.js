// Step 1 of the admin login: send the visitor to GitHub to sign in.
// Needs GITHUB_CLIENT_ID in Vercel → Settings → Environment Variables.
const crypto = require('crypto');

module.exports = (req, res) => {
  const id = process.env.GITHUB_CLIENT_ID;
  if (!id) { res.statusCode = 500; return res.end('GITHUB_CLIENT_ID is missing in Vercel → Settings → Environment Variables.'); }
  const host = req.headers['x-forwarded-host'] || req.headers.host;
  const state = crypto.randomBytes(16).toString('hex');
  const url = 'https://github.com/login/oauth/authorize?' + new URLSearchParams({
    client_id: id,
    redirect_uri: `https://${host}/api/callback`,
    scope: 'repo,user',
    state,
  });
  res.setHeader('Set-Cookie', `oauth_state=${state}; Path=/api; HttpOnly; Secure; SameSite=Lax; Max-Age=600`);
  res.statusCode = 302;
  res.setHeader('Location', url);
  res.end();
};
