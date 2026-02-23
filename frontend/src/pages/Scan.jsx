import { useState } from 'react';
import { scanEncryptedImage } from '../services/api';
import ImageUploader from '../components/ImageUploader';
import JobStatusPoller from '../components/JobStatusPoller';
import QRDisplay from '../components/QRDisplay';

export default function Scan() {
  const [encryptedPhoto, setEncryptedPhoto] = useState(null);
  const [jobId, setJobId] = useState(null);
  const [qrBlob, setQrBlob] = useState(null);
  const [error, setError] = useState(null);

  const handleScan = async () => {
    if (!encryptedPhoto) {
      setError('Please upload the encrypted photo.');
      return;
    }
    setError(null);
    setQrBlob(null);
    setJobId(null);
    try {
      const res = await scanEncryptedImage(encryptedPhoto);
      setJobId(res.job_id);
    } catch (err) {
      setError(err.message || 'Scan failed');
    }
  };

  const handleComplete = (blob) => {
    setQrBlob(blob);
    setJobId(null);
  };

  return (
    <div style={styles.page}>
      <h2>Scan Encrypted Photo</h2>
      <p style={styles.hint}>Upload the photo that contains the hidden UPI QR.</p>
      <ImageUploader label="Encrypted photo" onFileSelect={setEncryptedPhoto} />
      {error && <p style={styles.error}>{error}</p>}
      <button type="button" onClick={handleScan} style={styles.btn} disabled={!encryptedPhoto}>
        Scan Photo
      </button>
      <JobStatusPoller jobId={jobId} onComplete={handleComplete} onError={setError} />
      {qrBlob && (
        <>
          <QRDisplay imageBlob={qrBlob} />
          <p style={styles.payLabel}>Scan with PhonePe / GPay to pay</p>
        </>
      )}
    </div>
  );
}

const styles = {
  page: { maxWidth: 480, margin: '24px auto', padding: 24 },
  hint: { color: '#666', marginBottom: 16, fontSize: 14 },
  error: { color: '#c00', marginTop: 8 },
  btn: { padding: '10px 20px', cursor: 'pointer', marginTop: 8 },
  payLabel: { marginTop: 16, color: '#666', fontSize: 14, textAlign: 'center' },
};
