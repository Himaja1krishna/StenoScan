import { Link } from 'react-router-dom';

export default function Home() {
  return (
    <div style={styles.page}>
      <h1 style={styles.title}>StegoScan</h1>
      <p style={styles.subtitle}>Hide UPI payment QR inside any photo</p>
      <p style={styles.desc}>
        Upload your photo and a PhonePe/GPay QR image. We hide the UPI data invisibly in the
        image using LSB steganography. The photo looks normal. Use Scan to extract the QR and pay.
      </p>
      <div style={styles.buttons}>
        <Link to="/generate" style={styles.primaryBtn}>Generate Encrypted Photo</Link>
        <Link to="/scan" style={styles.secondaryBtn}>Scan Encrypted Photo</Link>
      </div>
    </div>
  );
}

const styles = {
  page: { maxWidth: 560, margin: '40px auto', padding: 24, textAlign: 'center' },
  title: { fontSize: '2rem', marginBottom: 8 },
  subtitle: { color: '#666', marginBottom: 16 },
  desc: { color: '#555', lineHeight: 1.6, marginBottom: 32 },
  buttons: { display: 'flex', flexDirection: 'column', gap: 12, alignItems: 'center' },
  primaryBtn: {
    display: 'inline-block',
    padding: '12px 24px',
    backgroundColor: '#1a1a2e',
    color: '#fff',
    textDecoration: 'none',
    borderRadius: 8,
  },
  secondaryBtn: {
    display: 'inline-block',
    padding: '12px 24px',
    border: '2px solid #1a1a2e',
    color: '#1a1a2e',
    textDecoration: 'none',
    borderRadius: 8,
  },
};
