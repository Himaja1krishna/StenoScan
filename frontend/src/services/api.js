/**
 * All backend API calls. Base URL from env or default.
 */
const API_BASE = process.env.REACT_APP_API_URL || 'http://localhost:8000';

export async function generateEncryptedImage(photo, qrImage) {
  const form = new FormData();
  form.append('user_photo', photo);
  form.append('qr_image', qrImage);
  const res = await fetch(`${API_BASE}/api/v1/generate`, {
    method: 'POST',
    body: form,
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: res.statusText }));
    throw new Error(err.detail || 'Generate failed');
  }
  return res.json();
}

export async function scanEncryptedImage(encryptedPhoto) {
  const form = new FormData();
  form.append('encrypted_photo', encryptedPhoto);
  const res = await fetch(`${API_BASE}/api/v1/scan`, {
    method: 'POST',
    body: form,
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: res.statusText }));
    throw new Error(err.detail || 'Scan failed');
  }
  return res.json();
}

/**
 * Poll job status. Returns { status } or image blob when complete.
 * When status is 'complete', the response is the image (blob); otherwise JSON.
 */
export async function pollJobStatus(jobId) {
  const res = await fetch(`${API_BASE}/api/v1/jobs/${jobId}`);
  const contentType = res.headers.get('content-type') || '';
  if (contentType.includes('application/json')) {
    if (!res.ok) throw new Error((await res.json()).detail || res.statusText);
    return res.json();
  }
  if (contentType.includes('image/') && res.ok) {
    return { status: 'complete', blob: await res.blob() };
  }
  if (!res.ok) throw new Error(res.statusText);
  return res.json();
}
