import { useState } from 'react'
import { ToastContainer, toast } from 'react-toastify'
import 'react-toastify/dist/ReactToastify.css'
import { FiFileText, FiTarget, FiZap, FiCpu } from 'react-icons/fi'
import { analyzeResume, matchJob, clearResume } from './api/client'
import FileUpload from './components/FileUpload'
import ResumeResults from './components/ResumeResults'
import JobMatchResults from './components/JobMatchResults'

function App() {
  const [file, setFile] = useState(null)
  const [analyzing, setAnalyzing] = useState(false)
  const [matching, setMatching] = useState(false)
  const [resumeData, setResumeData] = useState(null)
  const [matchData, setMatchData] = useState(null)
  const [jobDesc, setJobDesc] = useState('')
  const [activeTab, setActiveTab] = useState('analysis')

  const handleAnalyze = async () => {
    if (!file) return toast.warn('Please upload a resume PDF first')
    setAnalyzing(true)
    setResumeData(null)
    setMatchData(null)
    try {
      const res = await analyzeResume(file)
      setResumeData(res.data.data)
      setActiveTab('analysis')
      toast.success('Resume analyzed successfully')
    } catch (err) {
      toast.error(err.response?.data?.detail || 'Analysis failed')
    } finally {
      setAnalyzing(false)
    }
  }

  const handleMatch = async () => {
    if (!resumeData) return toast.warn('Analyze a resume first')
    if (jobDesc.trim().length < 20) return toast.warn('Job description must be at least 20 characters')
    setMatching(true)
    setMatchData(null)
    try {
      const res = await matchJob(jobDesc)
      setMatchData(res.data.data)
      setActiveTab('match')
      toast.success('Job match completed')
    } catch (err) {
      toast.error(err.response?.data?.detail || 'Matching failed')
    } finally {
      setMatching(false)
    }
  }

  const handleClear = async () => {
    setFile(null)
    setResumeData(null)
    setMatchData(null)
    setJobDesc('')
    setActiveTab('analysis')
    try { await clearResume() } catch { /* ignore */ }
  }

  const isLoading = analyzing || matching

  return (
    <>
      <header className="app-header">
        <div>
          <h1><span>AI</span> Resume Analyzer</h1>
          <p>Powered by Llama 3.3 via Groq</p>
        </div>
        <span className="header-badge"><FiCpu style={{ marginRight: 4 }} /> LLM-Powered</span>
      </header>

      <div className="app-container">
        <div className="two-column">
          {/* Left Panel — Upload & Job Match */}
          <div style={{ display: 'flex', flexDirection: 'column', gap: 20 }}>
            <div className="card">
              <div className="card-header"><FiFileText size={18} /><h3>Upload Resume</h3></div>
              <div className="card-body">
                <FileUpload file={file} onFileSelect={setFile} onRemove={handleClear} disabled={isLoading} />
                <div style={{ display: 'flex', gap: 8, marginTop: 16 }}>
                  <button className="btn btn-primary btn-full" onClick={handleAnalyze} disabled={!file || isLoading}>
                    <FiZap /> {analyzing ? 'Analyzing...' : 'Analyze Resume'}
                  </button>
                </div>
              </div>
            </div>

            <div className="card">
              <div className="card-header"><FiTarget size={18} /><h3>Job Match</h3></div>
              <div className="card-body">
                <textarea
                  className="jd-textarea"
                  placeholder="Paste the job description here to see how well your resume matches..."
                  value={jobDesc}
                  onChange={(e) => setJobDesc(e.target.value)}
                  disabled={!resumeData || isLoading}
                  aria-label="Job description"
                />
                <button
                  className="btn btn-primary btn-full"
                  style={{ marginTop: 12 }}
                  onClick={handleMatch}
                  disabled={!resumeData || isLoading || jobDesc.trim().length < 20}
                >
                  <FiTarget /> {matching ? 'Matching...' : 'Match Against JD'}
                </button>
              </div>
            </div>
          </div>

          {/* Right Panel — Results */}
          <div className="card" style={{ minHeight: 400 }}>
            {isLoading ? (
              <div className="loading-overlay">
                <div className="spinner"></div>
                <p>{analyzing ? 'Analyzing your resume with AI...' : 'Matching against job description...'}</p>
                <p style={{ fontSize: '0.75rem', color: 'var(--gray-400)', marginTop: 8 }}>This may take 15-30 seconds</p>
              </div>
            ) : !resumeData && !matchData ? (
              <div className="empty-state">
                <FiFileText size={48} />
                <h3>No analysis yet</h3>
                <p>Upload a resume PDF and click Analyze to get started.</p>
              </div>
            ) : (
              <>
                <div style={{ padding: '16px 24px 0' }}>
                  <div className="tabs">
                    <button className={`tab-btn ${activeTab === 'analysis' ? 'active' : ''}`} onClick={() => setActiveTab('analysis')}>
                      Resume Analysis
                    </button>
                    <button className={`tab-btn ${activeTab === 'match' ? 'active' : ''}`} onClick={() => setActiveTab('match')} disabled={!matchData}>
                      Job Match
                    </button>
                  </div>
                </div>
                <div className="card-body">
                  {activeTab === 'analysis' && <ResumeResults data={resumeData} />}
                  {activeTab === 'match' && <JobMatchResults data={matchData} />}
                </div>
              </>
            )}
          </div>
        </div>
      </div>

      <ToastContainer position="top-right" autoClose={3000} hideProgressBar={false} newestOnTop closeOnClick pauseOnHover theme="light" />
    </>
  )
}

export default App
