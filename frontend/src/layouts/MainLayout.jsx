// MainLayout.jsx
// Bố cục chính của ứng dụng: thanh tiêu đề phía trên và vùng kết quả đánh giá.
import Topbar from "./Topbar.jsx";

export default function MainLayout({ onReset, children }) {
  return <div className="app-shell">

    {/* Thanh tiêu đề chung */}
    <Topbar onReset={onReset} />

    <main className="workspace">
      {/* Nội dung kết quả đánh giá được truyền qua children */}
      <section className="results-panel">{children}</section>

    </main>
    
  </div>;
}
