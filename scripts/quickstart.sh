#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="373"
SKILL_SLUG="hpe-cosmetic-claim-substantiation"
REPO_URL="https://github.com/vbc-official/hpe-cosmetic-claim-substantiation.git"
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
  printf '  - %s: %s\n' "Danh sách Claims dự kiến" "Toàn bộ câu chữ tuyên bố công dụng định in trên bao bì, website, video quảng cáo (ví dụ: 'dưỡng ẩm 24h', 'giảm mụn sau 7 ngày')."
  printf '  - %s: %s\n' "Công thức & Tài liệu từ nhà máy" "Bảng thành phần INCI, nồng độ hoạt chất và dữ liệu thử nghiệm từ nhà cung cấp nguyên liệu hoặc nhà máy gia công."
  printf '  - %s: %s\n' "Kết quả thử nghiệm thành phẩm" "Các báo cáo test lâm sàng (Clinical test), test kích ứng (Patch test), test chỉ số chống nắng (SPF/PA) hoặc khảo sát người dùng (nếu có)."
  printf '  - %s: %s\n' "Nhóm đối tượng khách hàng" "Sản phẩm dành cho da thường, da nhạy cảm, phụ nữ mang thai hay trẻ em (yêu cầu mức độ bằng chứng an toàn cao hơn)."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bảng Ma trận thẩm định Claims (Claim Substantiation Matrix) đối chiếu từng câu chữ với bằng chứng tương ứng."
  printf '%s\n' "2. [ ] Danh mục loại hình thử nghiệm cần đặt hàng phòng Lab (SPF, Patch test, Corneometer, Consumer test) cho từng dòng sản phẩm."
  printf '%s\n' "3. [ ] Bộ quy chuẩn viết chú thích (Disclaimer) hợp lệ cho bao bì và nội dung quảng cáo."
  printf '%s\n' "4. [ ] Hồ sơ bằng chứng công dụng hoàn chỉnh sẵn sàng lưu trữ trong Phần 4 của PIF."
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
