const hash = window.location.hash.substring(1);
const params = new URLSearchParams(hash);
const token = params.get('access_token');
const id_token = params.get('id_token');
const token_type = params.get('token_type');

function decodeJWT(id){
    const parts = id.split('.');
    const payload = parts[1];

    // Convert base64url → base64
    const base64 = payload.replace(/-/g, '+').replace(/_/g, '/');

    // Decode base64
    const json = decodeURIComponent(
        window.atob(base64)
        .split('')
        .map(c => '%' + ('00' + c.charCodeAt(0).toString(16)).slice(-2))
        .join('')
    );

    return JSON.parse(json);
}

const decoded = decodeJWT(id_token)
const twitch_username = decoded.preferred_username

if (token) {
fetch('/redirect', {
    method: 'POST',
    headers: {'Content-Type': 'application/x-www-form-urlencoded'},
    body: `token=` + encodeURIComponent(token)+`&username=` + encodeURIComponent(twitch_username)+`&token_type=` + encodeURIComponent(token_type)
});
if (token) {
    document.getElementById('status').innerText = 'Login successful! You can close this window. Here is your username ' + (twitch_username);
} else{
    document.getElementById('status').innerText = 'Login failed. No token found.';
}

}