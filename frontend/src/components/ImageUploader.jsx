import { useState, useRef } from 'react';

export default function ImageUploader({ label, onFileSelect, accept = 'image/*' }) {
  const [preview, setPreview] = useState(null);
  const [fileName, setFileName] = useState('');
  const inputRef = useRef(null);

  const handleChange = (e) => {
    const file = e.target.files?.[0];
    if (!file) return;
    setFileName(file.name);
    const url = URL.createObjectURL(file);
    setPreview(url);
    onFileSelect?.(file);
  };

  const clear = () => {
    if (preview) URL.revokeObjectURL(preview);
    setPreview(null);
    setFileName('');
    onFileSelect?.(null);
    if (inputRef.current) inputRef.current.value = '';
  };

  return (
    <div style={styles.container}>
      {label && <label style={styles.label}>{label}</label>}
      <div
        style={styles.dropZone}
        onClick={() => inputRef.current?.click()}
        role="button"
        tabIndex={0}
        onKeyDown={(e) => e.key === 'Enter' && inputRef.current?.click()}
        onDragOver={(e) => { e.preventDefault(); e.currentTarget.style.borderColor = '#4a9'; }}
        onDragLeave={(e) => { e.currentTarget.style.borderColor = '#555'; }}
        onDrop={(e) => {
          e.preventDefault();
          e.currentTarget.style.borderColor = '#555';
          const file = e.dataTransfer.files?.[0];
          if (file) {
            setFileName(file.name);
            setPreview(URL.createObjectURL(file));
            onFileSelect?.(file);
          }
        }}
      >
        <input
          ref={inputRef}
          type="file"
          accept={accept}
          onChange={handleChange}
          style={styles.input}
        />
        {preview ? (
          <div style={styles.previewWrap}>
            <img src={preview} alt="Preview" style={styles.preview} />
            <span style={styles.name}>{fileName}</span>
            <button type="button" onClick={clear} style={styles.clearBtn}>Clear</button>
          </div>
        ) : (
          <span style={styles.placeholder}>Drop image here or click to upload</span>
        )}
      </div>
    </div>
  );
}

const styles = {
  container: { marginBottom: 16 },
  label: { display: 'block', marginBottom: 6, fontWeight: 500 },
  dropZone: {
    border: '2px dashed #555',
    borderRadius: 8,
    padding: 24,
    textAlign: 'center',
    cursor: 'pointer',
    minHeight: 120,
  },
  input: { display: 'none' },
  placeholder: { color: '#888' },
  previewWrap: { display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 8 },
  preview: { maxWidth: 200, maxHeight: 120, objectFit: 'contain' },
  name: { fontSize: 12, color: '#888' },
  clearBtn: { padding: '4px 12px', cursor: 'pointer' },
};
