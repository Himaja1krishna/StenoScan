import { useState } from 'react';
import { generateEncryptedImage } from '../services/api';
import ImageUploader from '../components/ImageUploader';
import JobStatusPoller from '../components/JobStatusPoller';
import DownloadButton from '../components/DownloadButton';

export default function Generate() {
  const [photo, setPhoto] = useState(null);
  const [qrImage, setQrImage] = useState(null);
  const [jobId, setJobId] = useState(null);
  const [encryptedBlob, setEncryptedBlob] = useState(null);
  const [error, setError] = useState(null);
  const [photoName, setPhotoName] = useState('photo');

  const handleGenerate = async () => {
    if (!photo || !qrImage) {
      setError('Please upload both your photo and the QR image.');
      return;
    }
    setError(null);
    setEncryptedBlob(null);
    setJobId(null);
    try {
      setPhotoName(photo.name || 'photo');
      const res = await generateEncryptedImage(photo, qrImage);
      setJobId(res.job_id);
    } catch (err) {
      setError(err.message || 'Generate failed');
    }
  };

  const handleComplete = (blob) => {
    setEncryptedBlob(blob);
    setJobId(null);
  };

  return (
    <div style={styles.page}>
      <h2>Generate Encrypted Photo</h2>
      <p style={styles.hint}>Step 1: Your photo. Step 2: Your PhonePe/GPay QR image.</p>
      <ImageUploader label="Your photo (PNG/JPG)" onFileSelect={setPhoto} />
      <ImageUploader label="QR code image" onFileSelect={setQrImage} />
      {error && <p style={styles.error}>{error}</p>}
      <button type="button" onClick={handleGenerate} style={styles.btn} disabled={!photo || !qrImage}>
        Generate Encrypted Photo
      </button>
      <JobStatusPoller jobId={jobId} onComplete={handleComplete} onError={setError} />
      {encryptedBlob && <DownloadButton blob={encryptedBlob} originalFileName={photoName} />}
    </div>
  );
}

const styles = {
  page: { maxWidth: 480, margin: '24px auto', padding: 24 },
  hint: { color: '#666', marginBottom: 16, fontSize: 14 },
  error: { color: '#c00', marginTop: 8 },
  btn: { padding: '10px 20px', cursor: 'pointer', marginTop: 8 },
};
