#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="321"
SKILL_SLUG="fnb-supplier-fresh-produce-qc"
REPO_URL="https://github.com/vbc-official/fnb-supplier-fresh-produce-qc.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Danh mục nguyên liệu tươi sống" "Các nhóm hàng nhập hằng ngày: thịt gia súc/gia cầm, thủy hải sản, rau củ quả, trứng, sữa và hàng khô."
  printf '  - %s: %s\n' "Tiêu chuẩn kỹ thuật (Spec Sheet)" "Yêu cầu kích cỡ (size con/kg), độ tươi, tỷ lệ mạ băng tối đa cho phép và bao bì của từng mặt hàng."
  printf '  - %s: %s\n' "Dụng cụ kiểm tra tại khu nhận hàng" "Cân điện tử đã hiệu chuẩn, nhiệt kế đầu dò (Probe Thermometer), khay/rổ ráo nước và khu vực nhận hàng có mái che sạch sẽ."
  printf '  - %s: %s\n' "Đơn đặt hàng (PO) đã duyệt" "Số lượng và đơn giá đã chốt trước với nhà cung cấp để đối chiếu khi nhận."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Tài liệu SOP Quy trình nhận hàng 5 bước cho Thủ kho và Bếp."
  printf '%s\n' "2. [ ] Bảng tiêu chuẩn cảm quan và nhiệt độ nhận hàng (Receiving Quality Chart) cho 6 nhóm thực phẩm."
  printf '%s\n' "3. [ ] Mẫu Biên bản từ chối nhận hàng / Ghi nhận thiếu cân trả hàng (Credit Memo Request)."
  printf '%s\n' "4. [ ] Checklist chứng từ đầu vào hợp lệ (Hóa đơn GTGT, Kiểm dịch, Bảng kê 01/TNDN)."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
