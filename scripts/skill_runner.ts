import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
