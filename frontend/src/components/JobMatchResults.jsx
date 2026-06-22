import { FiCheckCircle, FiXCircle } from 'react-icons/fi'
import ScoreRing from './ScoreRing'

function JobMatchResults({ data }) {
  if (!data) return null

  return (
    <div>
      <div className="score-section">
        <ScoreRing score={data.match_score} label="Job Match" />
        <div>
          <h3 style={{ fontSize: '1.1rem', fontWeight: 700, color: 'var(--gray-900)' }}>Job Match Score</h3>
          <p style={{ fontSize: '0.85rem', color: 'var(--gray-500)', marginTop: 4 }}>{data.summary}</p>
        </div>
      </div>

      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 16, marginBottom: 24 }}>
        {data.matched_skills?.length > 0 && (
          <div className="result-section">
            <h4>Matched Skills</h4>
            <div className="tag-list">
              {data.matched_skills.map((s, i) => <span key={i} className="tag tag-match">{s}</span>)}
            </div>
          </div>
        )}
        {data.missing_skills?.length > 0 && (
          <div className="result-section">
            <h4>Missing Skills</h4>
            <div className="tag-list">
              {data.missing_skills.map((s, i) => <span key={i} className="tag tag-missing">{s}</span>)}
            </div>
          </div>
        )}
      </div>

      {data.keyword_analysis?.length > 0 && (
        <div className="result-section">
          <h4>Keyword Analysis</h4>
          <table className="keyword-table">
            <thead>
              <tr><th>Keyword</th><th>Status</th><th>Context</th></tr>
            </thead>
            <tbody>
              {data.keyword_analysis.map((k, i) => (
                <tr key={i}>
                  <td style={{ fontWeight: 600 }}>{k.keyword}</td>
                  <td>
                    {k.found
                      ? <span className="keyword-found"><FiCheckCircle /> Found</span>
                      : <span className="keyword-missing"><FiXCircle /> Missing</span>}
                  </td>
                  <td style={{ color: 'var(--gray-500)', fontSize: '0.8rem' }}>{k.context}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      {data.recommendations?.length > 0 && (
        <div className="result-section">
          <h4>Recommendations</h4>
          <ul className="rec-list">
            {data.recommendations.map((r, i) => <li key={i}>🎯 {r}</li>)}
          </ul>
        </div>
      )}

      {data.ats_tips?.length > 0 && (
        <div className="result-section">
          <h4>ATS Optimization Tips</h4>
          <ul className="rec-list">
            {data.ats_tips.map((t, i) => <li key={i}>⚡ {t}</li>)}
          </ul>
        </div>
      )}
    </div>
  )
}

export default JobMatchResults
