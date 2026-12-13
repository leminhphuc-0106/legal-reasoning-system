// CandidateOverview.jsx
// Thẻ tóm tắt thông tin nhận diện của hồ sơ ứng viên: họ tên, mã hồ sơ,
// loại đối tượng, hình thức khen thưởng và thời điểm xét.
import Icon from "../common/Icon.jsx";

const SUBJECT_LABEL = {
  CA_NHAN: "Cá nhân",
  TAP_THE: "Tập thể",
};

export default function CandidateOverview({ candidate }) {
  const initials = candidate.name
    .split(" ")
    .slice(-2)
    .map(part => part[0])
    .join("")
    .toUpperCase();

  const data = candidate.data || {};
  const subject = SUBJECT_LABEL[data.DOI_TUONG] || data.DOI_TUONG || "Chưa xác định";
  const award = data.LOAI_XET || "Chưa xác định hình thức khen thưởng";
  const reviewedAt = data.THOI_DIEM_XET || "Chưa cập nhật thời điểm xét";

  return (
    <article className="overview-card">
      <div className="candidate-avatar">{initials || "HS"}</div>

      <div className="candidate-main">
        <div className="candidate-name-row">
          <h3>{candidate.name}</h3>
          <span className="candidate-id">{candidate.id}</span>
          <span className="candidate-subject">{subject}</span>
        </div>

        <p className="candidate-position">{award}</p>

        <div className="candidate-meta">
          <span>
            <Icon>◷</Icon> Thời điểm xét: {reviewedAt}
          </span>
          <span>
            <Icon>▤</Icon> Loại đối tượng: {subject}
          </span>
        </div>
      </div>
    </article>
  );
}
