// EvaluationPanel.jsx
// Khu vực chọn hồ sơ đang xem, hiển thị chi tiết đối chiếu tiêu chí ở cột
// phân tích và báo cáo đánh giá của Qwen ở cột bên cạnh.
import CandidateOverview from "./CandidateOverview.jsx";
import PredictionHero from "./PredictionHero.jsx";
import SummaryCard from "./SummaryCard.jsx";
import CriteriaList from "./CriteriaList.jsx";
import ReportPanel from "./ReportPanel.jsx";
import Icon from "../common/Icon.jsx";

export default function EvaluationPanel({
  candidates,
  reports,
  isLoading,
  selectedId,
  onSelectCandidate,
  filter,
  setFilter,
}) {
  // Xác định hồ sơ đang xem, nếu không tìm thấy thì dùng hồ sơ đầu tiên.
  const selectedCandidate = candidates.find(item => item.id === selectedId) ?? candidates[0];
  const selectedIndex = candidates.indexOf(selectedCandidate);
  const selectedReport = selectedIndex >= 0 ? reports[selectedIndex] : "";

  // Xử lí đổi hồ sơ đang xem và đưa bộ lọc về trạng thái tất cả.
  function handleSelectCandidate(event) {
    onSelectCandidate(event.target.value);
    setFilter("all");
  }

  return <>
    {/* Thanh chọn hồ sơ đang xem */}
    <div className="candidate-toolbar">
      <label htmlFor="candidate-select"><Icon>♙</Icon> Hồ sơ đang xem</label>
      <select
        id="candidate-select"
        value={selectedCandidate?.id ?? ""}
        onChange={handleSelectCandidate}
      >
        {candidates.map(candidate =>
          <option key={candidate.id} value={candidate.id}>{candidate.name} — {candidate.id}</option>)}
      </select>
      <span className="candidate-count">{candidates.length} hồ sơ</span>
    </div>

    {/* Bố cục hai cột: phân tích tiêu chí và báo cáo Qwen */}
    {selectedCandidate ?
      <div className="evaluation-layout">
        <div className="evaluation-main">
          <PredictionHero candidate={selectedCandidate} />
          <CandidateOverview candidate={selectedCandidate} />
          <SummaryCard candidate={selectedCandidate} />
          <CriteriaList
            candidate={selectedCandidate}
            filter={filter}
            setFilter={setFilter}
          />
          <div className="disclaimer">
            <Icon>ⓘ</Icon><p><strong>Lưu ý: </strong>
              Tỷ lệ đạt chỉ là thống kê tiêu chí, không tự động thay thế kết luận pháp lý hoặc quyết định của người có thẩm quyền.</p>
          </div>
        </div>

        <ReportPanel
          candidate={selectedCandidate}
          report={selectedReport}
          isLoading={isLoading}
        />
      </div> :
      <div className="empty-state">
        Chưa có kết quả đánh giá. Hãy thêm văn bản tiêu chí và hồ sơ ứng viên, sau đó chọn “Xét hồ sơ”.
      </div>}
  </>;
}
