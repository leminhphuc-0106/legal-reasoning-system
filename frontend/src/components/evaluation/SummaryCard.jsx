// SummaryCard.jsx
// Thẻ tổng quan: confidence score, phân bố PASS / UNCERTAIN / FAIL
// và tỷ lệ bao phủ tiêu chí của hồ sơ.
import { buildCriteria, confidenceScore } from "../../utils/metrics.js";

export default function SummaryCard({ candidate }) {
  const coverage = candidate?.coverage || {};
  const { pass, uncertain, fail, total } = buildCriteria(candidate);
  const confidence = confidenceScore(candidate);

  const totalSafe = total || 1;
  const passPct = (pass.length / totalSafe) * 100;
  const uncertainPct = (uncertain.length / totalSafe) * 100;
  const failPct = (fail.length / totalSafe) * 100;

  const summary = candidate?.summary
    || `Hồ sơ ${candidate?.name || ""} đạt ${pass.length}/${total} tiêu chí, `
      + `${uncertain.length} tiêu chí cần xác minh và ${fail.length} tiêu chí chưa đạt.`;

  return (
    <article className="summary-card">
      <div className="summary-header">
        <div>
          <p className="eyebrow">Tổng quan phân tích</p>
          <h3>Mức độ đáp ứng tiêu chí</h3>
        </div>

        <div className="score">
          <strong>{Math.round(Number(coverage.coverage_percentage) || 0)}%</strong>
          <span>Đạt tiêu chí</span>
        </div>
      </div>

      {/* Thanh tiến trình phân đoạn theo trạng thái */}
      <div className="segmented-progress" role="img" aria-label="Phân bố trạng thái tiêu chí">
        <span className="seg pass" style={{ width: `${passPct}%` }} />
        <span className="seg uncertain" style={{ width: `${uncertainPct}%` }} />
        <span className="seg fail" style={{ width: `${failPct}%` }} />
      </div>

      <div className="summary-stats">
        <div className="stat-item pass">
          <span className="stat-dot pass-dot" />
          <div>
            <strong>{pass.length}</strong>
            <span>PASS · Đạt tiêu chí</span>
          </div>
        </div>

        <div className="stat-item uncertain">
          <span className="stat-dot pending-dot" />
          <div>
            <strong>{uncertain.length}</strong>
            <span>UNCERTAIN · Cần xác minh</span>
          </div>
        </div>

        <div className="stat-item fail">
          <span className="stat-dot fail-dot" />
          <div>
            <strong>{fail.length}</strong>
            <span>FAIL · Chưa đạt</span>
          </div>
        </div>
      </div>

      <div className="summary-meta">
        <span>Confidence Score: <strong>{confidence}%</strong></span>
        <span>Tổng số tiêu chí: <strong>{total}</strong></span>
      </div>

      <p className="summary-note">{summary}</p>
    </article>
  );
}
