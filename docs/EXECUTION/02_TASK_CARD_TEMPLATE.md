# TASK CARD – TEMPLATE

```yaml
task_id: PREFIX-000
title: ""
phase: ""
status: NOT_STARTED
approval_status: NOT_APPROVED
source_reference:
  master_spec_section: ""
  implementation_plan_page: ""
  requirement_ids: []
  business_rule_ids: []
  screen_ids: []
  database_entities: []
depends_on: []
workspace_root: "$HOME/HEM"
preflight:
  pwd_verified: false
  git_status_recorded: false
  checkpoint_recorded: false
  backup_required: true
allowed_files_create: []
allowed_files_modify: []
forbidden_paths:
  - "$HOME/AI-DOCUMENT"
  - "$HOME/AI-DOCUMENT-ANDROID"
  - "$HOME/AI-DOCUMENT/V7"
  - "$HOME/AI-DOCUMENT/V9"
  - "$HOME/AI-DOCUMENT/V10"
  - "$HOME/.config/opencode"
  - "$HOME/.termux"
steps: []
commands: []
tests:
  format: []
  analyze: []
  unit: []
  widget: []
  integration: []
  regression: []
acceptance_criteria: []
evidence: []
attempts: 0
max_repair_attempts: 3
blockers: []
user_decision_required: []
result: null
approved_by_user: false
```

## Checklist trước khi chạy
- [ ] Đọc phiếu task nguồn trong DOCX.
- [ ] Xác minh task dependencies.
- [ ] Xác minh `pwd -P` nằm dưới `$HOME/HEM`.
- [ ] Ghi `git status --short --branch`.
- [ ] Xác định tệp allowlist.
- [ ] Sao lưu trước khi sửa file hiện có.
- [ ] Không chạy lệnh phá hủy.
- [ ] Xác định lệnh test mục tiêu và regression.
- [ ] Có điều kiện dừng rõ ràng.

## Checklist sau khi chạy
- [ ] Ghi tệp tạo/sửa.
- [ ] Ghi lệnh và exit code.
- [ ] Lưu stdout/stderr hoặc log.
- [ ] Lưu test result và ảnh chụp nếu cần.
- [ ] Ghi lỗi và số lần sửa.
- [ ] Kiểm tra diff ngoài phạm vi.
- [ ] Chỉ đề xuất PASSED khi đủ bằng chứng.
- [ ] Chờ người dùng duyệt.
