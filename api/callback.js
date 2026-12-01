// Step 2 of the admin login: GitHub sends the visitor back here; we swap the code
// for a token and hand it to the admin window (Decap CMS protocol).
// Needs GITHUB_CLIENT_ID and GITHUB_CLIENT_SECRET in Vercel → Settings → Environment Variables.

const page = (status, content) => `<!doctype html><html><body style="font:14px Helvetica,Arial,sans-serif;padding:24px">
<p>${status === 'success' ? 'Signed in — you can close this window.' : 'Sign-in failed.'}</p>
<script>
(function () {
  var msg = 'authorization:github:${status}:' + ${JSON.stringify(JSON.stringify(content))};
  function receive(e) {
    if (e.origin !== window.location.origin) return;
    window.opener.postMessage(msg, e.origin);
    window.removeEventListener('message', receive);
  }
  window.addEventListener('message', receive, false);
  if (window.opener) window.opener.postMessage('authorizing:github', window.location.origin);
})();
</script></body></html>`;

module.exports = async (req, res) => {
  res.setHeader('Content-Type', 'text/html; charset=utf-8');
  try {
    const u = new URL(req.url, 'https://x');
    const code = u.searchParams.get('code');
    const state = u.searchParams.get('state');
    const cookie = (req.headers.cookie || '').match(/(?:^|;\s*)oauth_state=([^;]+)/);
    if (!code) throw new Error('No code from GitHub.');
    if (!cookie || cookie[1] !== state) throw new Error('Sign-in expired, please try again.');
    const r = await fetch('https://github.com/login/oauth/access_token', {
      method: 'POST',
      headers: { Accept: 'application/json', 'Content-Type': 'application/json' },
      body: JSON.stringify({
        client_id: process.env.GITHUB_CLIENT_ID,
        client_secret: process.env.GITHUB_CLIENT_SECRET,
        code,
      }),
    });
    const data = await r.json();
    if (!data.access_token) throw new Error(data.error_description || 'GitHub did not return a token.');
    res.setHeader('Set-Cookie', 'oauth_state=; Path=/api; Max-Age=0');
    res.end(page('success', { token: data.access_token, provider: 'github' }));
  } catch (e) {
    res.statusCode = 200;
    res.end(page('error', { message: String(e.message || e) }));
  }
};
