// ResultsHeading.jsx
// Tiêu đề khu vực kết quả đối chiếu hồ sơ và nút xuất báo cáo.
import Icon from "../common/Icon.jsx";

export default function ResultsHeading() {
  const handleExport = () => window.print();

  return (
    <div className="results-heading">
      <div className="title-results-heading">
        <div className="heading-chips">
          <span className="chip chip-blue">Knowledge Graph</span>
          <span className="chip chip-violet">Semantic Matching</span>
          <span className="chip chip-teal">Confidence Scoring</span>
        </div>
        <h2>Kết quả đối chiếu hồ sơ</h2>
        <p className="section-subtitle">
          AI Analytics · Mức độ đáp ứng tiêu chí và kết luận dự đoán cho từng hồ sơ ứng viên
        </p>
      </div>
      <button className="button button-secondary export-button" onClick={handleExport}>
        <Icon>⇩</Icon> Xuất báo cáo
      </button>
    </div>
  );
}
