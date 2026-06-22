import { useCallback } from 'react'
import { useDropzone } from 'react-dropzone'
import { FiUploadCloud, FiFile, FiX } from 'react-icons/fi'

function FileUpload({ file, onFileSelect, onRemove, disabled }) {
  const onDrop = useCallback((accepted) => {
    if (accepted.length > 0) onFileSelect(accepted[0])
  }, [onFileSelect])

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: { 'application/pdf': ['.pdf'] },
    maxFiles: 1,
    disabled,
  })

  return (
    <div>
      <div {...getRootProps()} className={`dropzone ${isDragActive ? 'active' : ''}`}>
        <input {...getInputProps()} aria-label="Upload resume PDF" />
        <FiUploadCloud size={40} />
        <p>
          <span className="highlight">Click to upload</span> or drag and drop
        </p>
        <p style={{ fontSize: '0.75rem', color: 'var(--gray-400)', marginTop: 4 }}>
          PDF only, max 5MB
        </p>
      </div>
      {file && (
        <div className="file-info">
          <FiFile size={20} style={{ color: 'var(--primary)' }} />
          <div>
            <div className="name">{file.name}</div>
            <div className="size">{(file.size / 1024).toFixed(1)} KB</div>
          </div>
          <button className="remove" onClick={onRemove} aria-label="Remove file" disabled={disabled}>
            <FiX size={16} />
          </button>
        </div>
      )}
    </div>
  )
}

export default FileUpload
