import { FiAward, FiAlertTriangle, FiArrowUpCircle } from 'react-icons/fi'
import ScoreRing from './ScoreRing'

function ResumeResults({ data }) {
  if (!data) return null

  return (
    <div>
      <div className="score-section">
        <ScoreRing score={data.overall_score} label="Resume Quality" />
        <div>
          <h3 style={{ fontSize: '1.1rem', fontWeight: 700, color: 'var(--gray-900)' }}>Resume Quality Score</h3>
          <p style={{ fontSize: '0.85rem', color: 'var(--gray-500)', marginTop: 4 }}>{data.summary}</p>
        </div>
      </div>

      {data.skills?.length > 0 && (
        <div className="result-section">
          <h4>Skills ({data.skills.length})</h4>
          <div className="tag-list">
            {data.skills.map((s, i) => (
              <span key={i} className={`tag tag-${s.proficiency}`} title={`${s.category} — ${s.proficiency}`}>
                {s.name}
              </span>
            ))}
          </div>
        </div>
      )}

      {data.experience?.length > 0 && (
        <div className="result-section">
          <h4>Experience</h4>
          {data.experience.map((exp, i) => (
            <div key={i} className="exp-card">
              <div className="role">{exp.role}</div>
              <div className="meta">{[exp.company, exp.duration].filter(Boolean).join(' · ')}</div>
              {exp.highlights?.length > 0 && (
                <ul>{exp.highlights.map((h, j) => <li key={j}>{h}</li>)}</ul>
              )}
            </div>
          ))}
        </div>
      )}

      {data.education?.length > 0 && (
        <div className="result-section">
          <h4>Education</h4>
          <div className="tag-list">
            {data.education.map((e, i) => <span key={i} className="tag tag-skill">{e}</span>)}
          </div>
        </div>
      )}

      {data.strengths?.length > 0 && (
        <div className="result-section">
          <h4><FiAward style={{ marginRight: 6 }} />Strengths</h4>
          <ul className="rec-list">
            {data.strengths.map((s, i) => <li key={i}>✅ {s}</li>)}
          </ul>
        </div>
      )}

      {data.gaps?.length > 0 && (
        <div className="result-section">
          <h4><FiAlertTriangle style={{ marginRight: 6 }} />Gaps</h4>
          {data.gaps.map((g, i) => (
            <div key={i} className={`gap-item ${g.severity}`}>
              <span className="severity">{g.severity}</span>
              <div>
                <div className="text">{g.area}</div>
                <div className="suggestion">{g.suggestion}</div>
              </div>
            </div>
          ))}
        </div>
      )}

      {data.improvements?.length > 0 && (
        <div className="result-section">
          <h4><FiArrowUpCircle style={{ marginRight: 6 }} />Improvements</h4>
          <ul className="rec-list">
            {data.improvements.map((imp, i) => <li key={i}>💡 {imp}</li>)}
          </ul>
        </div>
      )}
    </div>
  )
}

export default ResumeResults
