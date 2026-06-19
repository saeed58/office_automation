def serialize_position(position):
    if not position:
        return None

    return {
        "id": position.id,
        "title": getattr(position, "title", str(position)),
    }


def serialize_letter_basic(letter):
    return {
        "id": letter.id,
        "letter_number": letter.letter_number,
        "subject": letter.subject,
        "status": letter.status,
        "created_at": letter.created_at.isoformat() if letter.created_at else None,
        "creator_position": serialize_position(getattr(letter, "creator_position", None)),
        "sender_position": serialize_position(getattr(letter, "sender_position", None)),
    }


def serialize_referrals(ref):
    return {
        "id": ref.id,
        "letter": serialize_letter_basic(ref.letter),
        "from_position": serialize_position(ref.from_position),
        "to_position": serialize_position(ref.to_position),
        "seen_at": ref.seen_at.isoformat() if ref.seen_at else None,
        "deadline_at": ref.deadline_at.isoformat() if getattr(ref, "deadline_at", None) else None,
        "is_done": getattr(ref, "is_done", False),
        "created_at": ref.created_at.isoformat() if ref.created_at else None,
    }


def serialize_referrals(refs):
    return [serialize_referrals(ref) for ref in refs]


def serialize_letters(letters):
    return [serialize_letter_basic(letter) for letter in letters]
