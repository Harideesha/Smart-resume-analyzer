import { CircularProgressbar, buildStyles } from 'react-circular-progressbar'
import 'react-circular-progressbar/dist/styles.css'

function ScoreRing({ score, label }) {
  const color = score >= 75 ? '#10b981' : score >= 50 ? '#f59e0b' : '#ef4444'

  return (
    <div className="score-ring" role="img" aria-label={`${label}: ${score} out of 100`}>
      <CircularProgressbar
        value={score}
        text={`${score}`}
        styles={buildStyles({
          textSize: '1.8rem',
          textColor: color,
          pathColor: color,
          trailColor: '#f3f4f6',
          pathTransitionDuration: 0.8,
        })}
      />
    </div>
  )
}

export default ScoreRing
