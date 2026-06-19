def serialize_letter(letter):

    return {
        "id": str(letter.id),
        "letter_number": letter.letter_number,
        "subject": letter.subject,
        "status": letter.status,
        "created_at": letter.created_at.isoformat(),
    }


def serialize_letters(letters):

    return [serialize_letter(l) for l in letters]
