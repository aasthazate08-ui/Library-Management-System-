def validate_book(book_id, title):
    if not book_id or not title:
        return False
    return True


def validate_member(member_id):
    if not member_id:
        return False
    return True