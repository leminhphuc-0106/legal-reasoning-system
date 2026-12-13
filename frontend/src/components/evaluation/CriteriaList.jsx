// CriteriaList.jsx
// Hiển thị mức độ đáp ứng và danh sách chi tiết các tiêu chí của hồ sơ
// theo ba trạng thái dự đoán: PASS / UNCERTAIN / FAIL.
import Icon from "../common/Icon.jsx";
import { buildCriteria, bestEvidence, formatLegalBasis } from "../../utils/metrics.js";

// Chuyển tên quan hệ trong Knowledge Graph thành cụm từ tiếng Việt.
const relationText = {
  AP_DUNG_CHO: "áp dụng cho",
  DAT_DANH_HIEU: "đạt danh hiệu",
  PHAI_DAT_DANH_HIEU: "phải đạt danh hiệu",
  DAT_TIEU_CHUAN: "đạt tiêu chuẩn",
  DAP_UNG_DIEU_KIEN: "đáp ứng điều kiện",
  CO_THANH_TICH: "có thành tích",
  CO_SANG_KIEN: "có sáng kiến",
  CO_CONG_TRINH_KHOA_HOC: "có công trình khoa học",
  CO_THAM_QUYEN_QUYET_DINH: "có thẩm quyền quyết định",
  DUOC_CONG_NHAN_BOI: "được công nhận bởi",
  CAN_CU_XET_TANG: "là căn cứ để xét tặng",
  DUOC_QUY_DINH_TAI: "được quy định tại",
  BAN_HANH_BOI: "được ban hành bởi",
  KE_THUA_TU: "kế thừa từ",
  DUOC_XET_TRONG_THOI_GIAN: "được xét trong thời gian",
  DUOC_BINH_XET_THONG_QUA: "được bình xét thông qua",
  THAM_GIA_QUY_TRINH: "tham gia quy trình"
};

const STATUS_LABEL = {
  pass: "PASS",
  uncertain: "UNCERTAIN",
  fail: "FAIL",
};

function formatPath(path = []) {
  if (!path.length) return [];

  const sentences = [];
  let current = path[0];
  let sentence = current.head;

  for (let i = 0; i < path.length; i++) {
    const relation = path[i];

    if (i > 0 && current.tail !== relation.head) {
      sentences.push(sentence);
      sentence = relation.head;
    }

    const predicate = relationText[relation.relation] || relation.relation;
    sentence += ` ${predicate} ${relation.tail}`;
    current = relation;
  }

  sentences.push(sentence);

  return sentences.map(text => {
    text = text.trim();
    return (
      text.charAt(0).toLocaleUpperCase("vi-VN") +
      text.slice(1).replace(/[.!?]*$/, "") +
      "."
    );
  });
}

export default function CriteriaList({ candidate, filter, setFilter }) {
  const { pass, uncertain, fail, total } = buildCriteria(candidate);

  // Giữ thứ tự hiển thị: đạt → cần xác minh → chưa đạt.
  const results = [...pass, ...uncertain, ...fail];

  const counts = {
    pass: pass.length,
    uncertain: uncertain.length,
    fail: fail.length,
  };

  const visibleResults = results.filter(item =>
    filter === "all" || item.status === filter
  );

  // Các tab lọc theo trạng thái dự đoán.
  const tabs = [
    ["all", `Tất cả (${total})`, "all"],
    ["pass", `PASS (${counts.pass})`, "pass"],
    ["uncertain", `UNCERTAIN (${counts.uncertain})`, "uncertain"],
    ["fail", `FAIL (${counts.fail})`, "fail"],
  ];

  return (
    <>
      <div className="criteria-heading">
        <div>
          <h3>
            <Icon>☷</Icon> Phân tích từng tiêu chí
          </h3>
          <p>Đối chiếu thành tích của hồ sơ với tiêu chí pháp lý trong Knowledge Graph</p>
        </div>

        <div className="filter-tabs">
          {tabs.map(([value, label, cls]) => (
            <button
              key={value}
              className={`filter-tab ${cls} ${filter === value ? "active" : ""}`}
              onClick={() => setFilter(value)}
            >
              {label}
            </button>
          ))}
        </div>
      </div>

      <div className="criteria-list">
        {visibleResults.map((item, index) => {
          const confidencePct = Math.round((item.confidence || 0) * 100);
          const evidence = bestEvidence(item);
          const pathSentences = formatPath(item.path || []);

          return (
            <article className={`criterion-card ${item.status}`} key={item.id}>
              <div className="criterion-top">
                <div className="criterion-title">
                  <span className="criterion-number">{index + 1}</span>
                  <div>
                    <h4>Tiêu chí tại {formatLegalBasis(item)}</h4>
                    <span className="criterion-status-text">
                      {item.status === "pass"
                        ? "Đạt tiêu chí"
                        : item.status === "uncertain"
                          ? "Cần xác minh thêm"
                          : "Chưa đạt tiêu chí"}
                    </span>
                  </div>
                </div>

                <span className={`status-badge ${item.status}`}>
                  <span className="badge-dot" />
                  {STATUS_LABEL[item.status]}
                </span>
              </div>

              {/* Thanh độ tin cậy của tiêu chí */}
              <div className="criterion-confidence">
                <div className="criterion-confidence-head">
                  <span>Độ tin cậy</span>
                  <strong>{confidencePct}%</strong>
                </div>
                <div className={`confidence-track ${item.status}`}>
                  <span style={{ width: `${confidencePct}%` }} />
                </div>
              </div>

              {/* Nội dung tiêu chí */}
              <div className="criterion-description">
                <strong>Nội dung tiêu chí:</strong>
                {pathSentences.length ? (
                  pathSentences.map((text, i) => <p key={i}>{text}</p>)
                ) : (
                  <p>Chưa có nội dung tiêu chí.</p>
                )}
              </div>

              {/* Lý do / bằng chứng mô hình đưa ra kết luận */}
              <div className={`criterion-reason ${item.status}`}>
                <strong>Vì sao mô hình kết luận:</strong>
                {item.status === "fail" ? (
                  <p>Không tìm thấy thành tích hoặc bằng chứng tương ứng trong hồ sơ.</p>
                ) : evidence ? (
                  <p>
                    Thành tích <b>“{evidence.input}”</b> khớp với tiêu chí{" "}
                    <b>“{evidence.matched_text}”</b> với độ tương đồng{" "}
                    <b>{Math.round((Number(evidence.similarity) || 0) * 100)}%</b>.
                  </p>
                ) : (
                  <p>Có thông tin đối chiếu nhưng chưa đủ căn cứ để kết luận chắc chắn.</p>
                )}
              </div>

              {/* Căn cứ pháp lý */}
              <div className="criterion-footer">
                <span>
                  <Icon>▧</Icon> Căn cứ: {formatLegalBasis(item)}
                </span>
              </div>
            </article>
          );
        })}

        {visibleResults.length === 0 && (
          <div className="empty-state">
            Không có tiêu chí nào thuộc trạng thái đang chọn.
          </div>
        )}
      </div>
    </>
  );
}
