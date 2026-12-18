#!/usr/bin/env python3
"""Python runner and input validator for hpe-cosmetic-claim-substantiation."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "373",
  "slug": "hpe-cosmetic-claim-substantiation",
  "title": "Kiểm chứng bằng chứng khoa học cho tuyên bố công dụng mỹ phẩm (Claims)",
  "description": "Thẩm định tính hợp pháp và bằng chứng khoa học cho các tuyên bố công dụng mỹ phẩm (Cosmetic Claims) như 'giảm nếp nhăn 30%', 'chống nắng SPF 50+', 'dịu nhẹ cho da nhạy cảm' trước khi đưa lên bao bì và truyền thông.",
  "category": "Y tế, Dược, Mỹ phẩm, TPCN & Giáo dục",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Danh sách Claims dự kiến",
      "detail": "Toàn bộ câu chữ tuyên bố công dụng định in trên bao bì, website, video quảng cáo (ví dụ: 'dưỡng ẩm 24h', 'giảm mụn sau 7 ngày')."
    },
    {
      "field": "Công thức & Tài liệu từ nhà máy",
      "detail": "Bảng thành phần INCI, nồng độ hoạt chất và dữ liệu thử nghiệm từ nhà cung cấp nguyên liệu hoặc nhà máy gia công."
    },
    {
      "field": "Kết quả thử nghiệm thành phẩm",
      "detail": "Các báo cáo test lâm sàng (Clinical test), test kích ứng (Patch test), test chỉ số chống nắng (SPF/PA) hoặc khảo sát người dùng (nếu có)."
    },
    {
      "field": "Nhóm đối tượng khách hàng",
      "detail": "Sản phẩm dành cho da thường, da nhạy cảm, phụ nữ mang thai hay trẻ em (yêu cầu mức độ bằng chứng an toàn cao hơn)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Sàng lọc Claims theo 6 Tiêu chí chung ASEAN (Common Criteria)",
      "actions": [
        "Kiểm tra từng tuyên bố qua 6 bộ lọc: Tuân thủ pháp luật (không nhận là thuốc); Trung thực; Có bằng chứng chứng minh; Thành thật (không bóp méo số liệu); Công bằng (không hạ thấp đối thủ); Giúp người tiêu dùng lựa chọn đúng.",
        "Loại bỏ ngay các tuyên bố vi phạm ranh giới thuốc (ví dụ: 'trị viêm da cơ địa', 'tiêu diệt 100% vi khuẩn gây bệnh', 'kích thích mọc tóc từ nang tóc chết')."
      ]
    },
    {
      "stepTitle": "Phân loại mức độ bằng chứng cần có cho từng loại Claim",
      "actions": [
        "Claims cảm quan / chủ quan (mềm mịn, thơm mát, thẩm thấu nhanh): có thể chứng minh bằng Khảo sát người dùng (Consumer Perception Test) với cỡ mẫu hợp lý (thường >= 30 người).",
        "Claims định lượng / sinh học / thời gian ('dưỡng ẩm 48h', 'giảm nếp nhăn 20%', 'SPF 50+ PA++++', 'không gây dị ứng'): BẮT BUỘC phải có báo cáo thử nghiệm máy móc/lâm sàng (Instrumental / In-vivo / Clinical Test) trên chính công thức thành phẩm."
      ]
    },
    {
      "stepTitle": "Kiểm tra tính hợp lệ của Báo cáo thử nghiệm (Test Report)",
      "actions": [
        "Xác minh dữ liệu thử nghiệm phải thực hiện trên chính công thức thành phẩm bán ra thị trường (không được lấy kết quả thử nghiệm riêng lẻ của 1 nhà cung cấp nguyên liệu để gán cho toàn bộ sản phẩm nếu nồng độ/nền khác nhau).",
        "Kiểm tra chuẩn phương pháp test (ví dụ ISO 24444 cho In-vivo SPF, Corneometer cho độ ẩm, Patch test cho Hypoallergenic/Sensitive skin)."
      ]
    },
    {
      "stepTitle": "Chuẩn hóa câu chữ Disclaimer (Chú thích đi kèm) trên bao bì/quảng cáo",
      "actions": [
        "Nếu nêu số liệu phần trăm ('90% người dùng thấy da sáng hơn'), bắt buộc ghi chú thích rõ nguồn khảo sát (ví dụ: '*Dựa trên kết quả khảo sát tự đánh giá của 50 người dùng sau 4 tuần sử dụng').",
        "Với tuyên bố 'Không chứa...' (Free-from, ví dụ Paraben-free, Sulfate-free), kiểm tra công thức 100% không có chất đó và không dùng cách nói gây hiểu nhầm rằng các chất được phép dùng hợp pháp là độc hại."
      ]
    },
    {
      "stepTitle": "Đóng gói hồ sơ Claim Substantiation vào Phần 4 của PIF",
      "actions": [
        "Tổng hợp toàn bộ báo cáo thử nghiệm, tài liệu khoa học và bản phê duyệt nội bộ lưu vào Phần 4 của Hồ sơ thông tin sản phẩm (PIF).",
        "Thiết lập quy trình chặn xuất bản: Team Marketing chỉ được phép đưa lên bao bì/quảng cáo các Claim đã có mã xác nhận từ bộ phận R&D/Pháp chế."
      ]
    }
  ],
  "rules": [
    "Nguyên tắc Thành phẩm vs Nguyên liệu: Dữ liệu hiệu quả của hoạt chất đơn lẻ từ nhà cung cấp KHÔNG tự động chứng minh cho thành phẩm cuối cùng, trừ khi thành phẩm dùng đúng nồng độ đó và có luận giải tương thích nền.",
    "Quy tắc Chú thích số liệu (Statistical Transparency): Mọi con số % hoặc mốc thời gian ('sau 7 ngày', 'dưỡng ẩm 24h') đều phải gắn kèm cỡ mẫu (n) và phương pháp đo.",
    "Quy tắc SPF/PA: Chỉ số chống nắng SPF/PA in trên nhãn bắt buộc phải có kết quả đo chuẩn ISO 24444 / ISO 24442 (hoặc tương đương được công nhận)."
  ],
  "pitfalls": [
    "Lấy kết quả test 'giảm thâm nám 50%' của một hoạt chất ở nồng độ 5% từ brochure nhà cung cấp, trong khi sản phẩm thực tế chỉ cho 0.5% hoạt chất đó.",
    "Tuyên bố 'An toàn tuyệt đối cho bà bầu và trẻ sơ sinh' hoặc 'Không gây kích ứng 100%' mà không có thử nghiệm lâm sàng chuyên biệt.",
    "In hàng loạt bao bì với các con số ấn tượng trước khi có báo cáo test từ phòng Lab, dẫn đến khi hậu kiểm không xuất trình được bằng chứng trong PIF."
  ],
  "checklist": [
    "Bảng Ma trận thẩm định Claims (Claim Substantiation Matrix) đối chiếu từng câu chữ với bằng chứng tương ứng.",
    "Danh mục loại hình thử nghiệm cần đặt hàng phòng Lab (SPF, Patch test, Corneometer, Consumer test) cho từng dòng sản phẩm.",
    "Bộ quy chuẩn viết chú thích (Disclaimer) hợp lệ cho bao bì và nội dung quảng cáo.",
    "Hồ sơ bằng chứng công dụng hoàn chỉnh sẵn sàng lưu trữ trong Phần 4 của PIF."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
