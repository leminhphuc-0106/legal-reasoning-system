// ReportPanel.jsx
// Khung riêng hiển thị báo cáo đánh giá do Qwen sinh ra, được trình bày
// theo dạng các mục phân tích để đồng bộ với giao diện AI dashboard.
import Icon from "../common/Icon.jsx";

// Tách văn bản báo cáo thành phần mở đầu và các mục đánh số.
function parseReport(text) {
  const lines = String(text || "").replace(/\r\n/g, "\n").split("\n");
  const intro = [];
  const sections = [];
  let current = null;

  for (const rawLine of lines) {
    const line = rawLine.trim();
    if (!line) continue;

    // Tiêu đề mục dạng "1. TÊN MỤC" hoặc "1) TÊN MỤC".
    const heading = line.match(/^(\d+)[.)]\s+(.+)$/);
    if (heading) {
      current = {
        number: heading[1],
        title: heading[2].replace(/[:：]\s*$/, ""),
        items: [],
      };
      sections.push(current);
      continue;
    }

    const bullet = line.match(/^[-*•+]\s+(.+)$/);
    const item = bullet
      ? { type: "bullet", text: bullet[1] }
      : { type: "text", text: line };

    if (current) current.items.push(item);
    else intro.push(item);
  }

  return { intro, sections };
}

function ReportItems({ items }) {
  return items.map((item, index) =>
    item.type === "bullet" ? (
      <p className="report-bullet" key={index}>
        <span className="report-bullet-dot" />
        <span>{item.text}</span>
      </p>
    ) : (
      <p className="report-paragraph" key={index}>{item.text}</p>
    )
  );
}

export default function ReportPanel({ candidate, report, isLoading }) {
  const { intro, sections } = parseReport(report);
  const hasReport = Boolean(report && report.trim());

  return (
    <aside className="qwen-panel">
      <div className="qwen-header">
        <span className="qwen-icon" aria-hidden="true">
          <Icon>✦</Icon>
        </span>
        <div className="qwen-title">
          <p className="eyebrow">AI Reasoning Report</p>
          <h3>Phân tích của Qwen</h3>
          <span className="qwen-candidate">{candidate?.name} · {candidate?.id}</span>
        </div>
        <span className={`qwen-status ${isLoading ? "loading" : "ready"}`}>
          {isLoading ? "Đang tạo" : "Qwen"}
        </span>
      </div>

      <div className="qwen-body">
        {isLoading && !hasReport ? (
          <div className="report-skeleton" aria-label="Đang tạo báo cáo">
            <span style={{ width: "92%" }} />
            <span style={{ width: "78%" }} />
            <span style={{ width: "86%" }} />
            <span style={{ width: "64%" }} />
            <span style={{ width: "88%" }} />
            <span style={{ width: "72%" }} />
          </div>
        ) : hasReport ? (
          <div className="report-sections">
            {intro.length > 0 && (
              <div className="report-intro">
                <ReportItems items={intro} />
              </div>
            )}

            {sections.map(section => (
              <section className="report-section" key={`${section.number}-${section.title}`}>
                <div className="report-section-head">
                  <span className="report-section-number">{section.number}</span>
                  <h4>{section.title}</h4>
                </div>
                <div className="report-section-body">
                  <ReportItems items={section.items} />
                </div>
              </section>
            ))}
          </div>
        ) : (
          <div className="qwen-empty">
            <span className="qwen-empty-icon"><Icon>✦</Icon></span>
            <strong>Chưa có báo cáo đánh giá</strong>
            <p>
              Báo cáo do Qwen sinh ra sẽ xuất hiện ở đây sau khi hồ sơ được xét
              và phân tích.
            </p>
          </div>
        )}
      </div>

      <div className="qwen-footer">
        <span className="qwen-model-chip">Qwen · Vietnamese LLM</span>
        <span className="qwen-footer-note">Kết quả do AI sinh, cần người có thẩm quyền xác nhận.</span>
      </div>
    </aside>
  );
}
