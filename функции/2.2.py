"""Проверка, входит ли ученик в тройку лидеров по баллам."""


def check_winners(scores, student_score):
    """Проверить, находится ли балл ученика среди трёх лучших результатов.

    Args:
        scores: Список баллов всех участников.
        student_score: Балл проверяемого ученика.
    """
    scores_no_dubs = list(set(scores))
    scores_no_dubs = sorted(scores_no_dubs)

    winners_scores = [
        scores_no_dubs[-1],
        scores_no_dubs[-2],
        scores_no_dubs[-3],
    ]

    if student_score in winners_scores:
        print("Вы в тройке победителей!")

    else:
        print("Вы не попали в тройку победителей.")


scores = [10, 10, 10, 10, 10, 5, 2]
student_score = 2
check_winners(scores, student_score)