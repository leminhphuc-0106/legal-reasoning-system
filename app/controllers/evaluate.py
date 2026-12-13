async def evaluate_controller(
    criteria_file,
    candidate_files
):
    import json
    from fastapi import HTTPException 
    from app.services.workflows import flow_evaluate
    from app.utils.timing_utils import start_run
    from app.utils.pipeline_logger import start_logger
    #Kiểm tra file đầu vào
    if not candidate_files:
        raise HTTPException(
            status_code=400,
            detail="Không có danh sách ứng viên, vui lòng nhập"
        )

    if criteria_file.content_type != "application/pdf":
        raise HTTPException(
            status_code=400,
            detail="File tiêu chí phải là PDF"
        )

    # Bắt đầu ghi nhận thời gian chạy cho lượt xét này.
    timer = start_run()
    # Tạo file txt ghi lại kết quả từng bước của lượt chạy này.
    logger = start_logger(run_id=timer.run_id)

    #FLOW 1: Xây dựng đồ thị từ file tiêu chí
    criteria_bytes = await criteria_file.read()
    from app.utils.criteria_cache import is_same_law, save_cache
    from app.services.graph_service import is_graph_ready, is_graph_embedding_ready

    # Nếu file luật không đổi và Knowledge Graph vẫn còn dữ liệu thì tái sử dụng,
    # chỉ chạy bước so khớp hồ sơ với luật thay vì chạy lại toàn bộ pipeline.
    criteria_unchanged = is_same_law(criteria_bytes) and is_graph_ready()
    skip_embedding_build = False

    if criteria_unchanged:
        # Bỏ qua phân đoạn, kế thừa ngữ cảnh, ViT5, lọc câu, GLiNER và build graph.
        skip_embedding_build = is_graph_embedding_ready()
        status_graph = {
            "message": "Bỏ qua xây dựng đồ thị: file luật không thay đổi, tái sử dụng Knowledge Graph đã có.",
            "reused": True
        }
        logger.message(
            "BƯỚC 1-7 - TÁI SỬ DỤNG KNOWLEDGE GRAPH",
            "File luật không thay đổi. Bỏ qua phân đoạn, kế thừa ngữ cảnh, ViT5, "
            "lọc câu, GLiNER và build graph; chỉ chạy bước so khớp hồ sơ với luật."
        )
    else:
        from app.services.workflows import flow_build
        status_graph = await flow_build(criteria_file=criteria_bytes, timer=timer, logger=logger)
        # Chỉ ghi nhận file luật khi build graph thành công để lần sau tái sử dụng.
        if status_graph and not status_graph.get("error"):
            save_cache(criteria_bytes, file_name=getattr(criteria_file, "filename", None))


    #FLOW 2: ĐÁNH GIÁ HỒ SƠ ỨNG VIÊN
    candidate_files_data = [
        (await file.read()).decode("utf-8")
        for file in candidate_files
    ]
    candidates = []
    for idx, candidate in enumerate(candidate_files_data, start=1):
        # Chạy pipeline đánh giá hồ sơ
        logger.section(f"ĐÁNH GIÁ HỒ SƠ {idx:02d}")
        mapped_results, criteria, data_candidate, coverage = flow_evaluate(
            candidate,
            logger=logger,
            skip_embedding_build=skip_embedding_build
        )
        # Tạo ID cho hồ sơ
        candidate_id = f"HS{idx:02d}"
        # Tên đối tượng xét thưởng
        candidate_name = (
            data_candidate.get("DOI_TUONG", f"Hồ sơ {candidate_id}")
        )
        # Ghép toàn bộ dữ liệu vào một hồ sơ
        candidate_result = {
            "id": candidate_id,
            "name": candidate_name,

            # Thông tin đã trích xuất từ hồ sơ
            "data": data_candidate,

            # Kết quả mapping với Knowledge Graph
            "mapped_results": mapped_results,

            # Các tiêu chí pháp lý tìm được
            "criteria": criteria,
            "coverage": coverage,

            # Mã lượt chạy để bước sinh báo cáo ghi chung một file CSV.
            "_timing_run_id": timer.run_id
        }

        candidates.append(candidate_result)
        # Ghi lại kết quả tổng hợp của hồ sơ vào file log của lượt chạy.
        logger.json(f"TỔNG HỢP KẾT QUẢ HỒ SƠ {candidate_id}", candidate_result)
    # Lưu kết quả JSON
    # with open(
    #     "app/result/predict_profile/predicted_profile.json",
    #     "w",
    #     encoding="utf-8"
    # ) as f:
    #     json.dump(candidates, f, ensure_ascii=False, indent=4)
    result = {
        "message": "Files received successfully",
        "candidate_files_count": len(candidates),
        "status_graph": status_graph,
        "candidates": candidates,
        "log_file": str(logger.path)
    }
    # Ghi lại trạng thái đồ thị và đường dẫn file log của lượt chạy.
    logger.json("TRẠNG THÁI XÂY DỰNG ĐỒ THỊ", status_graph)
    logger.message("KẾT THÚC LƯỢT CHẠY", f"File log: {logger.path}")
    from app.utils.controller_utils import check_coroutines
    check_coroutines(result)

    return result
