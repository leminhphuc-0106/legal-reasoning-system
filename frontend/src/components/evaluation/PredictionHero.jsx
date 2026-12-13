// PredictionHero.jsx
// Khối kết quả dự đoán nổi bật: kết luận PASS / UNCERTAIN / FAIL,
// Confidence Score, vòng donut phân bố tiêu chí và lý do mô hình kết luận.
import { buildCriteria, overallVerdict, confidenceScore, buildReasons } from "../../utils/metrics.js";

const VERDICT_META = {
  pass: {
    badge: "PASS",
    title: "Đạt tiêu chí",
    description: "Hồ sơ đáp ứng đầy đủ các tiêu chí đã truy xuất từ văn bản pháp luật.",
  },
  uncertain: {
    badge: "UNCERTAIN",
    title: "Chưa đủ thông tin",
    description: "Hồ sơ đáp ứng một phần tiêu chí hoặc có bằng chứng chưa đủ độ tin cậy.",
  },
  fail: {
    badge: "FAIL",
    title: "Không đạt tiêu chí",
    description: "Chưa tìm thấy bằng chứng đáp ứng các tiêu chí pháp lý trong hồ sơ.",
  },
};

export default function PredictionHero({ candidate }) {
  const { pass, uncertain, fail, total } = buildCriteria(candidate);
  const verdict = overallVerdict(candidate);
  const meta = VERDICT_META[verdict];

  const confidence = confidenceScore(candidate);
  const coverage = candidate?.coverage || {};
  const coveragePct = Math.round(Number(coverage.coverage_percentage) || 0);

  const reasons = buildReasons(candidate);

  // Tỷ lệ từng nhóm để vẽ donut bằng conic-gradient.
  const safeTotal = total || 1;
  const passPct = (pass.length / safeTotal) * 100;
  const uncertainPct = (uncertain.length / safeTotal) * 100;

  const donutStyle = total
    ? {
        background: `conic-gradient(
          var(--pass) 0 ${passPct}%,
          var(--uncertain) ${passPct}% ${passPct + uncertainPct}%,
          var(--fail) ${passPct + uncertainPct}% 100%
        )`,
      }
    : { background: "var(--line)" };

  // Vòng cung confidence bằng SVG.
  const radius = 52;
  const circumference = 2 * Math.PI * radius;
  const ringOffset = circumference * (1 - Math.min(confidence, 100) / 100);

  const groups = [
    { key: "pass", label: "PASS", count: pass.length, hint: "Đạt tiêu chí" },
    { key: "uncertain", label: "UNCERTAIN", count: uncertain.length, hint: "Cần xác minh" },
    { key: "fail", label: "FAIL", count: fail.length, hint: "Chưa đạt" },
  ];

  return (
    <section className={`prediction-hero verdict-${verdict}`}>
      <div className="hero-top">
        <div className="hero-verdict">
          <span className="verdict-badge">
            <span className="verdict-dot" />
            {meta.badge}
          </span>
          <h3>{meta.title}</h3>
          <p>{meta.description}</p>
        </div>

        <div className="confidence-card">
          <div className="confidence-ring">
            <svg viewBox="0 0 120 120" role="img" aria-label={`Confidence ${confidence}%`}>
              <circle className="ring-track" cx="60" cy="60" r={radius} />
              <circle
                className="ring-value"
                cx="60"
                cy="60"
                r={radius}
                style={{
                  strokeDasharray: circumference,
                  strokeDashoffset: ringOffset,
                }}
              />
            </svg>
            <div className="ring-label">
              <strong>{confidence}%</strong>
              <span>Confidence</span>
            </div>
          </div>
          <div className="confidence-caption">
            <strong>Confidence Score</strong>
            <span>Độ tin cậy trung bình của các tiêu chí đã so khớp</span>
          </div>
        </div>
      </div>

      <div className="hero-body">
        <div className="distribution-card">
          <div className="donut" style={donutStyle}>
            <div className="donut-hole">
              <strong>{coveragePct}%</strong>
              <span>Coverage</span>
            </div>
          </div>
          <div className="distribution-legend">
            {groups.map(group => (
              <div className={`legend-item ${group.key}`} key={group.key}>
                <span className="legend-dot" />
                <span className="legend-label">{group.label}</span>
                <strong>{group.count}</strong>
              </div>
            ))}
            <div className="legend-total">
              Tổng <strong>{total}</strong> tiêu chí
            </div>
          </div>
        </div>

        <div className="hero-stats">
          {groups.map(group => {
            const pct = total ? Math.round((group.count / total) * 100) : 0;
            return (
              <div className={`hero-stat ${group.key}`} key={group.key}>
                <div className="hero-stat-top">
                  <span className="hero-stat-label">{group.label}</span>
                  <strong>{group.count}</strong>
                </div>
                <div className="hero-stat-bar">
                  <span style={{ width: `${pct}%` }} />
                </div>
                <span className="hero-stat-hint">{group.hint} · {pct}%</span>
              </div>
            );
          })}
        </div>
      </div>

      <div className="hero-reasons">
        <h4>Vì sao mô hình đưa ra dự đoán</h4>
        {reasons.length ? (
          <ul>
            {reasons.map((reason, index) => (
              <li className={`reason-item ${reason.status}`} key={index}>
                <span className="reason-icon">{reason.status === "pass" ? "✓" : reason.status === "fail" ? "✕" : "!"}</span>
                <div>
                  <strong>{reason.title}</strong>
                  <p>{reason.text}</p>
                </div>
              </li>
            ))}
          </ul>
        ) : (
          <p className="reason-empty">Chưa có đủ dữ liệu để giải thích kết luận của mô hình.</p>
        )}
      </div>
    </section>
  );
}
