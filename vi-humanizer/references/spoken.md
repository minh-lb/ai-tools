# Spoken Vietnamese (`spoken`)

Use for direct communication or text intended to resemble speech. Spoken language can be formal; it is not synonymous with casual speech.

| Context | Priority |
| --- | --- |
| Work chat | Main point, status, next action; established forms of address. |
| Conversation | Respond to the current turn; preserve attitude and address without inventing hierarchy. |
| Presentation or speech | Read-aloud rhythm, clear transitions, appropriate formality, and accurate figures. |
| Dialogue or script | Preserve each speaker's voice and distinguish dialogue from narration. |

## Forms of address by context

| Context | Approach |
| --- | --- |
| Direct AI response without an established convention | Neutral phrasing; use “tôi” if the actor must be explicit; do not assume “em” or “anh/chị”. |
| Colleagues with established anh–em address | Preserve the two roles; omit redundant pronouns where clear; do not switch to tôi–bạn. |
| Colleagues with an unclear relationship | Prefer pronoun-free phrasing; do not assume familiarity or hierarchy. |
| Explicit user preference | Apply consistently within the specified relationship, not to unrelated characters or recipients. |
| Multi-person dialogue | Preserve address per speaker–recipient pair rather than standardizing everyone. |

## Examples

| Before | After |
| --- | --- |
| Em xin phép được thông báo với anh rằng em đã hoàn tất việc kiểm tra PR. | Em kiểm tra PR xong rồi ạ. |
| Mình sẽ tiến hành kiểm tra lại phần migration trước khi thực hiện merge. | Mình sẽ kiểm tra lại phần migration trước khi merge. |
| Em đã kiểm tra PR rồi ạ. Anh xem giúp em phần migration nhé. (Established anh–em relationship.) | Em đã kiểm tra PR rồi, nhờ anh xem thêm phần migration. |
| Dạ anh, em gửi lại bản log mới nhất rồi ạ. (Direct AI response; no established address convention.) | Đã gửi lại bản log mới nhất. |
| Chị cho em xin thêm thông tin được không ạ? (Author's message with established chị–em relationship.) | Keep unchanged if appropriate to the relationship. |
| Kính thưa quý vị, theo kết quả đo trên staging, p95 giảm từ 480 ms xuống 320 ms. Chúng tôi chưa đo trên production. | Keep unchanged if the rhythm is already appropriate. |
| Có thể lỗi do Redis, nhưng mình chưa xác minh. | Preserve the uncertainty; keep unchanged. |

## Checks

- Is the text easy to say aloud and understand immediately?
- Can the listener tell who does what, when, and under which conditions?
- Do forms of address, particles, dialect, and formality fit the context?
- Has a formal speech been made inappropriately casual, or have unsupported emotions or fillers been added?
