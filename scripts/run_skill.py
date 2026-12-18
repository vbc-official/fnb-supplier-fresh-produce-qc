#!/usr/bin/env python3
"""Python runner and input validator for fnb-supplier-fresh-produce-qc."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "321",
  "slug": "fnb-supplier-fresh-produce-qc",
  "title": "Quy trình nhận hàng thực phẩm tươi sống, kiểm tra cảm quan và hóa đơn đầu vào",
  "description": "Thiết lập quy trình kiểm soát đầu vào (Receiving SOP) tại cửa kho bếp nhà hàng: kiểm tra nhiệt độ xe lạnh, đánh giá cảm quan thực phẩm tươi sống (thịt, cá, hải sản, rau củ), kiểm cân định lượng (trừ bì, trừ nước/mạ băng) và đối chiếu hóa đơn chứng từ hợp lệ.",
  "category": "F&B, Nhà hàng, Khách sạn & Du lịch",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Danh mục nguyên liệu tươi sống",
      "detail": "Các nhóm hàng nhập hằng ngày: thịt gia súc/gia cầm, thủy hải sản, rau củ quả, trứng, sữa và hàng khô."
    },
    {
      "field": "Tiêu chuẩn kỹ thuật (Spec Sheet)",
      "detail": "Yêu cầu kích cỡ (size con/kg), độ tươi, tỷ lệ mạ băng tối đa cho phép và bao bì của từng mặt hàng."
    },
    {
      "field": "Dụng cụ kiểm tra tại khu nhận hàng",
      "detail": "Cân điện tử đã hiệu chuẩn, nhiệt kế đầu dò (Probe Thermometer), khay/rổ ráo nước và khu vực nhận hàng có mái che sạch sẽ."
    },
    {
      "field": "Đơn đặt hàng (PO) đã duyệt",
      "detail": "Số lượng và đơn giá đã chốt trước với nhà cung cấp để đối chiếu khi nhận."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Chuẩn bị khu vực nhận hàng và đối chiếu Đơn đặt hàng (PO)",
      "actions": [
        "Đảm bảo khu vực nhận hàng sạch sẽ, có cân điện tử đặt trên mặt phẳng và rổ nhựa sạch; không đặt thực phẩm trực tiếp xuống nền đất.",
        "Kiểm tra Phiếu giao hàng của nhà cung cấp khớp với Đơn đặt hàng (PO) về tên hàng, quy cách và khung giờ giao hàng."
      ]
    },
    {
      "stepTitle": "Kiểm tra nhiệt độ bảo quản và điều kiện vệ sinh vận chuyển",
      "actions": [
        "Đo nhiệt độ tâm sản phẩm hoặc thùng xe bảo ôn bằng nhiệt kế: Hàng mát (thịt tươi, sữa, rau cắt sẵn) phải <= 5 độ C; Hàng đông lạnh phải <= -18 độ C (không có dấu hiệu rã đông rồi cấp đông lại như đá cục đóng tảng dưới đáy túi).",
        "Từ chối nhận ngay nếu xe vận chuyển chở chung thực phẩm sống với hóa chất tẩy rửa hoặc hàng hóa có mùi lạ."
      ]
    },
    {
      "stepTitle": "Đánh giá cảm quan từng nhóm thực phẩm tươi sống",
      "actions": [
        "Thịt: màu sắc tự nhiên, bề mặt khô ráo không nhớt, độ đàn hồi tốt khi ấn tay, không mùi ôi/hóa chất; có dấu kiểm dịch thú y (nếu là thịt heo/bò mảnh).",
        "Cá & Hải sản: mắt trong không đục, mang đỏ tươi không nhớt, vảy bám chắc, thịt săn chắc; Rau củ: tươi xanh, không dập nát úa vàng, không có mùi thuốc bảo vệ thực vật nồng."
      ]
    },
    {
      "stepTitle": "Cân kiểm tra trọng lượng tịnh (Net Weight) và trừ bì/đá",
      "actions": [
        "Lấy hàng ra khỏi thùng xốp/túi đá, để ráo nước trước khi cân (đối với hải sản/thịt ngâm nước); trừ chính xác trọng lượng rổ đựng (Tare Weight).",
        "Kiểm tra tỷ lệ mạ băng (Glazing) với hàng đông lạnh nếu nghi ngờ: chỉ thanh toán theo trọng lượng thực tế nhận được hoặc lập biên bản trả hàng ngay."
      ]
    },
    {
      "stepTitle": "Kiểm tra chứng từ pháp lý, ghi Sổ kiểm thực và đưa ngay vào kho",
      "actions": [
        "Kiểm tra hạn sử dụng (tối thiểu còn 2/3 hạn dùng đối với hàng đóng gói), hóa đơn điện tử/phiếu giao hàng và giấy chứng nhận kiểm dịch/ATTP (nếu có).",
        "Ký xác nhận vào Phiếu nhập kho, ghi chép Bước 1 Sổ kiểm thực 3 bước và chuyển hàng vào tủ mát/đông theo quy tắc FIFO trong vòng 15 phút."
      ]
    }
  ],
  "rules": [
    "Trọng lượng thanh toán thực tế (Net Weight) = Tổng trọng lượng cân được (Gross) - Trọng lượng bao bì/rổ đựng (Tare) - Trọng lượng đá/nước thừa.",
    "Ngưỡng nhiệt độ nhận hàng an toàn: Hàng tươi sống bảo quản mát từ 0 đến 4 độ C (tối đa 5 độ C); Hàng đông lạnh <= -18 độ C (từ chối nếu trên -12 độ C hoặc bị mềm bề mặt).",
    "Quy tắc 'Không có PO - Không nhận hàng' và 'Không ký nhận khi chưa cân kiểm tra'."
  ],
  "pitfalls": [
    "Ký nhận hàng theo trọng lượng ghi sẵn trên phiếu giao hàng của tài xế mà không cân lại, dẫn đến mất 5-10% trọng lượng do cân thiếu hoặc ngậm nước.",
    "Để hàng tươi sống (đặc biệt là sữa, thịt, hải sản) nằm chờ ở khu vực bếp nóng 1-2 tiếng sau khi nhận mới cất vào tủ lạnh.",
    "Mua hàng trôi nổi ngoài chợ không có hóa đơn cũng không lập Bảng kê 01/TNDN và thông tin người bán, dẫn đến vừa vi phạm ATTP vừa bị loại chi phí khi quyết toán thuế TNDN."
  ],
  "checklist": [
    "Tài liệu SOP Quy trình nhận hàng 5 bước cho Thủ kho và Bếp.",
    "Bảng tiêu chuẩn cảm quan và nhiệt độ nhận hàng (Receiving Quality Chart) cho 6 nhóm thực phẩm.",
    "Mẫu Biên bản từ chối nhận hàng / Ghi nhận thiếu cân trả hàng (Credit Memo Request).",
    "Checklist chứng từ đầu vào hợp lệ (Hóa đơn GTGT, Kiểm dịch, Bảng kê 01/TNDN)."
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


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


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
