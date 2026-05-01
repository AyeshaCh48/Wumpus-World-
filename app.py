from flask import Flask, render_template, jsonify, request
import random
import webbrowser
app = Flask(__name__, template_folder='.')

class KnowledgeBase:
    def __init__(self):
        self.facts = set()  # Stores safe literals
        self.total_steps = 0

    def tell(self, literal):
        self.facts.add(literal)

    def ask_is_safe(self, r, c):
        self.total_steps += 1
        # It is safe if KB contains NO-Pit and NO-Wumpus facts
        return f"-P_{r}_{c}" in self.facts and f"-W_{r}_{c}" in self.facts

game_state = {}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/start', methods=['POST'])
def start():
    global game_state
    data = request.json
    rows, cols = int(data['rows']), int(data['cols'])
    
    # 15% Pit probability as per manual
    pits = [(r, c) for r in range(rows) for c in range(cols) if (r, c) != (0, 0) and random.random() < 0.15]
    
    # Place Wumpus randomly (not on 0,0)
    wumpus = (0, 0)
    while wumpus == (0, 0):
        wumpus = (random.randint(0, rows-1), random.randint(0, cols-1))

    game_state = {
        'rows': rows, 'cols': cols, 'agent': [0, 0], 'pits': pits, 'wumpus': wumpus,
        'visited': [[0, 0]], 'safe_inferred': [[0, 0]], 'percepts': [], 
        'kb': KnowledgeBase(), 'game_over': False
    }
    
    game_state['kb'].tell("-P_0_0")
    game_state['kb'].tell("-W_0_0")
    process_logic(0, 0)
    return jsonify(get_payload())

def process_logic(x, y):
    kb = game_state['kb']
    neighbors = []
    for dx, dy in [(-1,0), (1,0), (0,-1), (0,1)]:
        nx, ny = x+dx, y+dy
        if 0 <= nx < game_state['rows'] and 0 <= ny < game_state['cols']:
            neighbors.append((nx, ny))

    # Detect hazards near current cell
    breeze = any(n in [tuple(p) for p in game_state['pits']] for n in neighbors)
    stench = any(n == tuple(game_state['wumpus']) for n in neighbors)

    game_state['percepts'] = (["Breeze"] if breeze else []) + (["Stench"] if stench else [])
    
    # Logic: If current square is clean, neighbors are safe
    if not breeze:
        for nx, ny in neighbors: kb.tell(f"-P_{nx}_{ny}")
    if not stench:
        for nx, ny in neighbors: kb.tell(f"-W_{nx}_{ny}")

    # Resolution Loop: Find all cells proven safe
    for r in range(game_state['rows']):
        for c in range(game_state['cols']):
            if [r, c] not in game_state['safe_inferred']:
                if kb.ask_is_safe(r, c):
                    game_state['safe_inferred'].append([r, c])

@app.route('/api/move', methods=['POST'])
def move():
    target = request.json['target']
    game_state['agent'] = target
    
    # If agent hits a pit or wumpus -> reveal them and end game
    if tuple(target) in [tuple(p) for p in game_state['pits']] or tuple(target) == tuple(game_state['wumpus']):
        game_state['game_over'] = True
    else:
        if target not in game_state['visited']:
            game_state['visited'].append(target)
            process_logic(target[0], target[1])
            
    return jsonify(get_payload())

def get_payload():
    return {
        'rows': game_state['rows'], 'cols': game_state['cols'],
        'agent': game_state['agent'], 'visited': game_state['visited'],
        'safe': game_state['safe_inferred'], 'percepts': game_state['percepts'],
        'game_over': game_state['game_over'], 'steps': game_state['kb'].total_steps,
        'pits': game_state['pits'] if game_state['game_over'] else [],
        'wumpus': game_state['wumpus'] if game_state['game_over'] else None
    }

if __name__ == '__main__':
   if __name__ == '__main__':
    # This line tells your computer to open the browser automatically
    webbrowser.open("http://127.0.0.1:5000") 
    app.run(debug=True, use_reloader=False)