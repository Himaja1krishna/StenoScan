import { useEffect, useState } from 'react';
import { pollJobStatus } from '../services/api';

const POLL_INTERVAL_MS = 2000;

export default function JobStatusPoller({ jobId, onComplete, onError }) {
  const [status, setStatus] = useState('pending');

  useEffect(() => {
    if (!jobId) return;

    const interval = setInterval(async () => {
      try {
        const data = await pollJobStatus(jobId);
        if (data.status === 'complete') {
          setStatus('complete');
          if (onComplete) onComplete(data.blob ?? data);
          return;
        }
        if (data.status === 'failed' || data.error) {
          setStatus('failed');
          if (onError) onError(data.error || 'Job failed');
          return;
        }
        setStatus(data.status || 'pending');
      } catch (err) {
        setStatus('failed');
        if (onError) onError(err.message || 'Poll failed');
      }
    }, POLL_INTERVAL_MS);

    return () => clearInterval(interval);
  }, [jobId, onComplete, onError]);

  if (!jobId) return null;
  if (status === 'complete' || status === 'failed') return null;

  return (
    <div style={styles.wrap}>
      <div style={styles.spinner} />
      <span>Status: {status}</span>
    </div>
  );
}

const styles = {
  wrap: { display: 'flex', alignItems: 'center', gap: 12, marginTop: 16 },
  spinner: {
    width: 20,
    height: 20,
    border: '2px solid #eee',
    borderTopColor: '#4a9',
    borderRadius: '50%',
    animation: 'spin 0.8s linear infinite',
  },
};
