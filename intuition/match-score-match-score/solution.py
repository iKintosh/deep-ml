def match(taste, movie):
    # taste: how much you like each genre [action, romance, horror, comedy]
    # movie: how much of each genre the movie has
    # return one number: how much you'll enjoy it
    match_score = 0
    for i, j in zip(taste, movie):
        match_score += i*j
    return match_score
