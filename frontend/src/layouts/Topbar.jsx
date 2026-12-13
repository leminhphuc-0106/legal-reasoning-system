// Topbar.jsx
// Thanh tiêu đề trên cùng: thương hiệu, trạng thái giao diện và nút đặt lại dữ liệu.

export default function Topbar({ onReset }) {
  return <header className="topbar">
    {/* Thương hiệu và mô tả hệ thống */}
    <div className="brand">
      <span className="brand-mark" aria-hidden="true">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.5"
          strokeLinecap="round" strokeLinejoin="round">
          <path d="M12 3v17" />
          <path d="M6.5 20.5h11" />
          <path d="M4.5 7h15" />
          <path d="M4.5 7l-2.3 4.6a3.1 3.1 0 0 0 4.6 0L4.5 7Z" />
          <path d="M19.5 7l-2.3 4.6a3.1 3.1 0 0 0 4.6 0L19.5 7Z" />
        </svg>
      </span>
      <div className="brand-text">
        <h1>Xét Khen Thưởng</h1>
        <p>Hệ thống hỗ trợ ra quyết định khen thưởng hành chính</p>
      </div>
      <span className="version">v1.0</span>
    </div>

    {/* Trạng thái hệ thống và nút khôi phục dữ liệu ban đầu */}
    <div className="top-actions">
      <span className="system-status"><span className="status-dot" />Sẵn sàng</span>
      <button className="button button-secondary" onClick={onReset}>Đặt lại</button>
    </div>
  </header>;
}
