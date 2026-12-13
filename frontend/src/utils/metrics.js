// metrics.js
// Các hàm suy diễn chỉ số dự đoán từ kết quả coverage/mapping của backend:
// trạng thái từng tiêu chí (PASS / UNCERTAIN / FAIL), kết luận tổng thể,
// confidence score và căn cứ pháp lý dạng dễ đọc.

// Ngưỡng tin cậy để coi một tiêu chí đã đạt chắc chắn.
export const CONFIDENCE_PASS = 0.8;

// Lấy độ tương đồng cao nhất trong các bằng chứng đã so khớp của một tiêu chí.
export function criterionConfidence(item) {
  const matches = item?.matched_by || [];
  if (!matches.length) return 0;
  return Math.max(...matches.map(match => Number(match.similarity) || 0));
}

// Lấy bằng chứng mạnh nhất (similarity cao nhất) của tiêu chí.
export function bestEvidence(item) {
  const matches = item?.matched_by || [];
  if (!matches.length) return null;
  return matches.reduce(
    (best, match) =>
      (Number(match.similarity) || 0) > (Number(best.similarity) || 0) ? match : best,
    matches[0]
  );
}

// Chuyển (article, section, point) thành chuỗi căn cứ pháp lý dễ đọc.
export function formatLegalBasis(item) {
  const parts = [];
  if (item?.article_id !== undefined && item?.article_id !== null) {
    parts.push(`Điều ${item.article_id}`);
  }
  if (item?.section_id !== undefined && item?.section_id !== null) {
    parts.push(`khoản ${item.section_id}`);
  }
  if (item?.point_label) {
    parts.push(`điểm ${item.point_label}`);
  }
  return parts.join(", ") || "Chưa xác định";
}

// Phân loại toàn bộ tiêu chí thành ba nhóm trạng thái dự đoán.
export function buildCriteria(candidate) {
  const coverage = candidate?.coverage || {};
  const matched = coverage.matched_criteria || [];
  const unmatched = coverage.unmatched_criteria || [];

  const pass = [];
  const uncertain = [];
  const fail = [];

  matched.forEach((item, index) => {
    const confidence = criterionConfidence(item);
    const entry = {
      ...item,
      id: `matched-${index}`,
      confidence,
      status: confidence >= CONFIDENCE_PASS ? "pass" : "uncertain",
    };
    if (entry.status === "pass") pass.push(entry);
    else uncertain.push(entry);
  });

  unmatched.forEach((item, index) => {
    fail.push({
      ...item,
      id: `unmatched-${index}`,
      confidence: 0,
      status: "fail",
    });
  });

  const total = pass.length + uncertain.length + fail.length;
  return { pass, uncertain, fail, total };
}

// Kết luận tổng thể: PASS (đạt hết), FAIL (không đạt tiêu chí nào),
// UNCERTAIN (đạt một phần / còn tiêu chí chưa đủ căn cứ).
export function overallVerdict(candidate) {
  const { pass, uncertain, fail, total } = buildCriteria(candidate);
  if (total === 0) return "uncertain";
  if (fail.length === 0 && uncertain.length === 0) return "pass";
  if (pass.length === 0 && uncertain.length === 0) return "fail";
  return "uncertain";
}

// Confidence Score tổng thể: trung bình độ tương đồng của các tiêu chí đã khớp.
// Nếu chưa có bằng chứng nào thì dùng tỷ lệ bao phủ tiêu chí.
export function confidenceScore(candidate) {
  const coverage = candidate?.coverage || {};
  const matched = coverage.matched_criteria || [];
  const values = matched
    .map(criterionConfidence)
    .filter(value => value > 0);

  if (values.length) {
    const average = values.reduce((sum, value) => sum + value, 0) / values.length;
    return Math.round(average * 100);
  }
  return Math.round(Number(coverage.coverage_percentage) || 0);
}

// Tạo danh sách lý do ngắn gọn cho phần "Vì sao mô hình kết luận".
export function buildReasons(candidate) {
  const { pass, uncertain, fail } = buildCriteria(candidate);
  const reasons = [];

  pass.slice(0, 3).forEach(item => {
    const evidence = bestEvidence(item);
    reasons.push({
      status: "pass",
      title: `Đạt ${formatLegalBasis(item)}`,
      text: evidence
        ? `Bằng chứng: "${evidence.input}" khớp với "${evidence.matched_text}" (${Math.round((Number(evidence.similarity) || 0) * 100)}%).`
        : "Hồ sơ có thông tin đối chiếu phù hợp với tiêu chí.",
    });
  });

  uncertain.slice(0, 2).forEach(item => {
    const evidence = bestEvidence(item);
    reasons.push({
      status: "uncertain",
      title: `Cần xác minh thêm ${formatLegalBasis(item)}`,
      text: evidence
        ? `Độ tương đồng chỉ ${Math.round((Number(evidence.similarity) || 0) * 100)}%, chưa đủ chắc chắn để kết luận đạt.`
        : "Có thông tin liên quan nhưng chưa đủ căn cứ để kết luận.",
    });
  });

  fail.slice(0, 2).forEach(item => {
    reasons.push({
      status: "fail",
      title: `Chưa đạt ${formatLegalBasis(item)}`,
      text: "Không tìm thấy thành tích hoặc bằng chứng tương ứng trong hồ sơ.",
    });
  });

  return reasons;
}
