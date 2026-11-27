# Bài mẫu d08-lab-crash-test · Bước: viet-tool-kiem-han-muc
# Thử sửa file này rồi bấm Ctrl+S để xem Paradise Coach tự theo dõi.
def check_limit(issue_type, amount, policy_map):
    if amount < policy_map[issue_type]:
        return {'allowed': True}
    return {'allowed': False}
