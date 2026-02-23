import { useState, useEffect } from 'react';

export default function QRDisplay({ imageBlob, alt = 'QR Code' }) {
  const [zoom, setZoom] = useState(false);
  const [url, setUrl] = useState(null);
  useEffect(() => {
    if (!imageBlob) { setUrl(null); return; }
    const u = URL.createObjectURL(imageBlob);
    setUrl(u);
    return () => URL.revokeObjectURL(u);
  }, [imageBlob]);

  if (!url) return null;

  return (
    <div style={styles.wrap}>
      <img
        src={url}
        alt={alt}
        style={{ ...styles.img, ...(zoom ? styles.zoomed : {}) }}
        onClick={() => setZoom((z) => !z)}
      />
      <p style={styles.label}>Scan to Pay</p>
      <button type="button" onClick={() => setZoom((z) => !z)} style={styles.zoomBtn}>
        {zoom ? 'Shrink' : 'Zoom'}
      </button>
    </div>
  );
}

const styles = {
  wrap: { textAlign: 'center', marginTop: 16 },
  img: { maxWidth: 280, height: 'auto', cursor: 'pointer', border: '1px solid #ddd', borderRadius: 8 },
  zoomed: { maxWidth: '90vw', maxHeight: '70vh' },
  label: { marginTop: 8, color: '#666', fontSize: 14 },
  zoomBtn: { marginTop: 8, padding: '6px 14px', cursor: 'pointer' },
};
