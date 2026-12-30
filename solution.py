
def solution(tokens, score, pinned, limit):
    n = len(tokens)

    # System prompt must fit within the token budget
    if tokens[0] >= limit:
        return [-1]

    # Find the earliest pinned message
    first_pinned = n

    for i in range(1, n):
        if pinned[i]:
            first_pinned = min(first_pinned, i)

    suffix_tokens = 0
    suffix_score = 0

    best_score = float('-inf')
    best_start = -1

    # Evaluate possible conversation suffixes
    for s in range(n - 1, 0, -1):
        suffix_tokens += tokens[s]
        suffix_score += score[s]

        # Ensure all pinned messages are included
        if s > first_pinned:
            continue

        # Enforce strict token budget
        if tokens[0] + suffix_tokens < limit:
            current_score = score[0] + suffix_score

            # Select the highest-scoring valid suffix
            if (current_score > best_score or
                (current_score == best_score and s > best_start)):
                best_score = current_score
                best_start = s

    if best_start == -1:
        return [-1]

    return [0] + list(range(best_start, n))
