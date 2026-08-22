def player(prev_play, opponent_history=[], my_history=[], my_play_history=[], state={}):
    # Reset history on new match start
    if prev_play == "":
        opponent_history.clear()
        my_history.clear()
        my_play_history.clear()
        state.clear()
        state['model'] = {}
        # Initial default move
        guess = "R"
        my_play_history.append(guess)
        return guess

    opponent_history.append(prev_play)

    # Dictionary defining counter-moves
    ideal_response = {'R': 'P', 'P': 'S', 'S': 'R'}

    # Use n-gram (length 4) pattern matching
    n = 4
    model = state['model']

    # Update state graph with last n sequence
    if len(opponent_history) >= n:
        seq = "".join(opponent_history[-n:])
        model[seq] = model.get(seq, 0) + 1

    # Predict opponent's next move based on current sequence of length (n - 1)
    if len(opponent_history) >= n - 1:
        prefix = "".join(opponent_history[-(n - 1):])
        
        # Look for possible next moves: 'R', 'P', 'S'
        potential_moves = [prefix + "R", prefix + "P", prefix + "S"]
        predicted_move = max(potential_moves, key=lambda key: model.get(key, 0))[-1]

        # If no previous frequency is recorded for this pattern, default to 'R'
        if model.get(prefix + predicted_move, 0) == 0:
            predicted_move = "R"
    else:
        predicted_move = "R"

    # Choose the winning move against predicted opponent choice
    guess = ideal_response[predicted_move]
    my_play_history.append(guess)

    return guess
