# Vietnamese editing patterns

These examples were developed for this skill. They are diagnostic aids, not a substitution dictionary. Interpret them in context and preserve meaningful elements.

## 1. Translationese and nominalization

| Before | After |
| --- | --- |
| Người dùng có khả năng thực hiện việc tải xuống tệp. | Người dùng có thể tải tệp xuống. |
| Hệ thống tiến hành thực hiện việc lưu dữ liệu. | Hệ thống lưu dữ liệu. |
| Việc kiểm tra dữ liệu được thực hiện bởi backend. | Backend kiểm tra dữ liệu. |
| Hệ thống cung cấp cho người dùng khả năng lọc theo trạng thái. | Người dùng có thể lọc theo trạng thái. |
| Trong trường hợp mà kết nối bị gián đoạn, client sẽ thử kết nối lại. | Khi kết nối bị gián đoạn, client sẽ thử kết nối lại. |

“Việc”, “được”, “bởi”, and “một cách” are not forbidden words. For example, “Tài khoản được tạo tự động” need not become active voice if the actor is unknown. “Tự động” carries information and must remain.

## 2. Long sentences, information order, and logical relationships

- Keep actors and actions close together. Put conditions before actions when they are prerequisites; retain meaningful temporal order.
- Split clauses when they carry distinct information. Do not stack short sentences just to create rhythm.
- Distinguish “do” (cause), “để” (purpose), “nếu” (condition), “mặc dù” (concession), “trừ” (exception), and “còn” (contrast).

**Before:** Nếu một yêu cầu bị từ chối do người dùng không có quyền, hệ thống sẽ tiến hành ghi lại lý do từ chối và sẽ không thực hiện thao tác mà người dùng yêu cầu.

**After:** Nếu từ chối yêu cầu vì người dùng không có quyền, hệ thống ghi lại lý do và không thực hiện thao tác được yêu cầu.

## 3. Sino-Vietnamese vocabulary, terminology, and translationese

Prefer words familiar to the reader; do not replace precise legal or business terms with near-synonyms. Sino-Vietnamese words are not inherently cumbersome.

| Wordy phrasing | More concise phrasing |
| --- | --- |
| tiến hành rà soát lại | rà soát lại |
| nhằm mục đích để | để |
| tại thời điểm hiện tại | hiện tại |
| thực hiện việc xác minh | xác minh |
| trong trường hợp phát sinh lỗi | khi xảy ra lỗi |

Preserve specialist terms such as “ủy quyền”, “xác thực”, “phân quyền”, “thẩm định”, and “quyết toán”. Do not treat “xác thực” and “phân quyền” as synonyms.

In technical documents, `API`, `endpoint`, `token`, `migration`, `cache`, or `rollback` may sound more natural to developers than forced translations. Follow established project terminology; for business audiences, prefer familiar terms. Define terms only if the source already defines them or the user requests additional content.

## 4. Forms of address, voice, and dialect

| Context | Approach |
| --- | --- |
| Internal chat | Preserve established anh/em, mình/bạn, abbreviations, and familiarity. |
| Customer email | Preserve appropriate address, greetings, thanks, and politeness. |
| Technical document | Prefer specific roles or components; do not insert “chúng ta” into every sentence. |
| Administrative document | Preserve required wording, organization names, authority, and conventions. |
| Personal writing | Preserve the author’s position, rhythm, tone, and characteristic vocabulary. |

Apply the forms-of-address rules in SKILL.md: the AI’s voice and the author’s voice are separate scopes. Do not assume anh/chị/em when the relationship is unclear; prefer neutral phrasing and use “tôi” when AI self-reference is necessary. Do not mechanically replace “mình” with “tôi” or “tụi mình” with “chúng tôi”. Retain appropriate regional vocabulary; standardize only when requested or required by the genre.

**Established anh–em relationship:** Em đã gửi lại bản log mới nhất ạ.

**Direct AI response without an established address convention:** Đã gửi lại bản log mới nhất.

**Revision:** Em xin phép được gửi đến anh bản báo cáo để anh có thể thực hiện việc xem xét. → Em gửi anh bản báo cáo để anh xem ạ. (Only when this address and tone are appropriate.)

## 5. Emphasis, formulaic patterns, and evidence

| Before | After |
| --- | --- |
| Điều đáng chú ý là hệ thống chỉ lưu log trong 30 ngày. | Hệ thống chỉ lưu log trong 30 ngày. |
| Không chỉ hỗ trợ xuất CSV mà hệ thống còn hỗ trợ xuất JSON. | Hệ thống hỗ trợ xuất CSV và JSON. |
| Hiệu suất được cải thiện, cụ thể là theo kết quả đo, p95 giảm từ 480 ms xuống 320 ms. | Theo kết quả đo, p95 giảm từ 480 ms xuống 320 ms. |
| Có thể nói rằng lỗi có khả năng xuất phát từ Redis, nhưng chưa có kết quả xác minh. | Lỗi có thể xuất phát từ Redis, nhưng chưa được xác minh. |

Do not remove necessary contrasts such as “Chỉ admin được xóa, người dùng thường chỉ được xem”. Do not strengthen certainty for rhetorical effect or invent figures to replace general claims. If “tốt hơn” is the author’s substantive assessment and no supporting detail is available, retain the original degree of evaluation.

## 6. Spelling, punctuation, and formatting

- Correct typos, tone marks, spacing, and punctuation in prose when the meaning is clear. Preserve text that may be a proper name or identifier.
- Do not remove dashes, parentheses, colons, bullets, or bold text merely because they are common in AI-generated writing.
- Preserve numeric, date, and unit conventions in data; do not change `1.000` to `1,000`, convert units, or resolve relative dates to absolute dates.
- Do not edit verbatim quotations, even when they contain spelling errors.

## 7. Genre-specific priorities

| Genre | Priority | Must preserve |
| --- | --- | --- |
| Chat | Direct responses, relationships, tone | Decisions, requirements, requests |
| Email | Clear purpose and action, appropriate politeness | Recipients, deadlines, commitments |
| SRS/BLS | Actors, permissions, conditions, rules | Obligation levels, scope, exceptions |
| SDD/API | Precise terminology and logic | Interfaces, error codes, facts, trade-offs |
| Report | Results, evidence, limitations | Figures, sources, verification status |
| Administrative/legal | Required conventions and prescribed wording | Authority, obligations, legal basis, validity |
| General writing | Author voice and narrative flow | Position and meaningful details |

## 8. When to leave text unchanged

A short, accurate, natural sentence does not need changes just to demonstrate that the skill ran. Legal language, quotations, and explicitly protected passages may need to remain unchanged even when long. Prefer the source whenever editing would reduce precision or erase the author’s distinctive voice.
