export default function DownloadButton({ blob, originalFileName = 'photo' }) {
  const name = originalFileName.replace(/\.[^.]+$/, '') || 'photo';
  const filename = `encrypted_${name}.png`;

  const handleDownload = () => {
    if (!blob) return;
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = filename;
    a.click();
    URL.revokeObjectURL(url);
  };

  if (!blob) return null;

  return (
    <div style={styles.wrap}>
      <button type="button" onClick={handleDownload} style={styles.btn}>
        Download encrypted photo
      </button>
      <span style={styles.name}>{filename}</span>
    </div>
  );
}

const styles = {
  wrap: { marginTop: 16, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 8 },
  btn: { padding: '10px 20px', cursor: 'pointer', fontSize: 16 },
  name: { fontSize: 12, color: '#666' },
};
