# NER_Extraction

Khung project huấn luyện NER với GLiNER. Bạn có thể chỉnh model, nhãn, dữ liệu và tham số trong `config.yaml`.

## Cấu trúc dữ liệu
Mỗi file JSON là một list các mẫu:
```json
[
  {
    "text": "Nguyễn Văn A được tặng Bằng khen.",
    "ner": [
      {"start": 0, "end": 12, "label": "CA_NHAN"},
      {"start": 25, "end": 34, "label": "HINH_THUC_KHEN_THUONG"}
    ]
  }
]
```
`start` tính từ 0, `end` là vị trí kết thúc không bao gồm ký tự tại vị trí đó. Hãy kiểm tra span khớp chính xác với chuỗi.

## Chạy
```bash
pip install -r requirements.txt
python runner.py
```

Lưu ý: `src/trainer.py` là điểm cần đối chiếu với API huấn luyện của phiên bản GLiNER bạn cài. GLiNER có nhiều phiên bản/API khác nhau; khung này để bạn tiếp tục hoàn thiện, không giả định mọi phiên bản đều tương thích.
