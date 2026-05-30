
import random
import streamlit as st

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Vocabulary Puzzle Generator",
    page_icon="🧩",
    layout="centered",
)

# -----------------------------
# CSS: Yonsei Blue + Cute UI
# -----------------------------
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(180deg, #eaf4ff 0%, #f7fbff 55%, #ffffff 100%);
    }

    .main-card {
        background-color: rgba(255, 255, 255, 0.92);
        padding: 28px 26px;
        border-radius: 28px;
        border: 2px solid #d7e9ff;
        box-shadow: 0 10px 28px rgba(0, 48, 135, 0.10);
        text-align: center;
        margin-bottom: 22px;
    }

    .emoji-title {
        font-size: 3.3rem;
        line-height: 1.1;
        margin-bottom: 6px;
    }

    .app-title {
        font-size: 2.35rem;
        font-weight: 850;
        color: #003087;
        margin-bottom: 10px;
    }

    .app-desc {
        font-size: 1.08rem;
        color: #20334d;
        line-height: 1.75;
    }

    .mode-card {
        background: #ffffff;
        border: 1.5px solid #d7e9ff;
        border-radius: 22px;
        padding: 18px;
        box-shadow: 0 6px 16px rgba(0, 48, 135, 0.08);
        margin-top: 10px;
    }

    .puzzle-box {
        background: #f4f9ff;
        border: 2px dashed #7cb7ff;
        border-radius: 22px;
        padding: 22px;
        text-align: center;
        font-size: 2.1rem;
        font-weight: 800;
        letter-spacing: 0.35rem;
        color: #003087;
        margin: 16px 0;
    }

    .small-note {
        color: #4d6480;
        font-size: 0.95rem;
    }

    div.stButton > button {
        border-radius: 999px;
        border: 1.5px solid #b9dcff;
        background: #ffffff;
        color: #003087;
        font-weight: 700;
        padding: 0.55rem 1.05rem;
        box-shadow: 0 4px 10px rgba(0, 48, 135, 0.08);
    }

    div.stButton > button:hover {
        border-color: #003087;
        color: #003087;
        background: #eef6ff;
    }

    .crossword-cell {
        width: 46px;
        height: 46px;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        margin: 3px;
        border-radius: 10px;
        background: white;
        border: 2px solid #7cb7ff;
        color: #003087;
        font-weight: 800;
        font-size: 1.1rem;
        box-shadow: 0 3px 8px rgba(0, 48, 135, 0.08);
    }

    .crossword-empty {
        width: 46px;
        height: 46px;
        display: inline-flex;
        margin: 3px;
        border-radius: 10px;
        background: transparent;
        border: 2px solid transparent;
    }

    .crossword-row {
        text-align: center;
        height: 53px;
        white-space: nowrap;
    }


    .cw-table {
        border-collapse: collapse;
        margin: 12px auto;
    }

    .cw-cell {
        width: 44px;
        height: 44px;
        border: 2px solid #003087;
        background: #ffffff;
        position: relative;
        text-align: center;
        vertical-align: middle;
        color: #003087;
        font-weight: 850;
        box-shadow: 0 2px 5px rgba(0, 48, 135, 0.06);
    }

    .cw-blank {
        width: 44px;
        height: 44px;
        border: 2px solid transparent;
        background: transparent;
    }

    .cw-num {
        position: absolute;
        top: 2px;
        left: 4px;
        font-size: 0.65rem;
        font-weight: 800;
        color: #1f4ea3;
    }

    .cw-letter {
        font-size: 1.15rem;
        line-height: 44px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# -----------------------------
# Vocabulary Lists
# -----------------------------
VOCABULARY_SETS = {
    "General Words": [
        "an", "be", "go", "up", "we", "my", "ox", "cat", "dog", "sun", "pen", "map",
        "book", "bird", "fish", "tree", "star", "moon", "green", "happy", "water",
        "music", "friend", "school", "flower", "orange", "animal", "family"
    ],
    "AWL Words": [
        "is", "as", "at", "in", "on", "aid", "area", "data", "goal", "role",
        "adult", "aware", "brief", "chart", "create", "factor", "method",
        "period", "policy", "theory"
    ],
    "Children's Vocabulary": [
        "me", "hi", "no", "toy", "mom", "dad", "egg", "bus", "hat", "ball",
        "bear", "duck", "frog", "milk", "apple", "tiger", "house", "rabbit",
        "cookie", "banana", "school"
    ],
    "TOEIC Vocabulary": [
        "ad", "hr", "it", "job", "pay", "tax", "fee", "hire", "desk", "form",
        "reply", "train", "order", "office", "client", "report", "budget",
        "market", "travel", "notice"
    ],
}

HINTS = {
    "an": "Article used before a vowel sound.",
    "be": "A verb meaning to exist.",
    "go": "To move from one place to another.",
    "up": "The opposite of down.",
    "we": "A pronoun for you and others together.",
    "my": "Something belonging to me.",
    "ox": "A strong farm animal.",
    "cat": "A small animal that says meow.",
    "dog": "A friendly animal that says woof.",
    "sun": "It shines in the sky during the day.",
    "pen": "You write with it.",
    "map": "It helps you find places.",
    "book": "You read it.",
    "bird": "An animal that can fly.",
    "fish": "An animal that lives in water.",
    "tree": "A tall plant with leaves.",
    "star": "It shines in the night sky.",
    "moon": "You can see it in the night sky.",
    "green": "The color of grass.",
    "happy": "Feeling good or joyful.",
    "water": "You drink it.",
    "music": "Sounds with rhythm and melody.",
    "friend": "Someone you like and spend time with.",
    "school": "A place where students learn.",
    "flower": "A colorful plant.",
    "orange": "A fruit and also a color.",
    "animal": "A living creature such as a dog or bird.",
    "family": "People who are related to you.",
    "aid": "Help or support.",
    "area": "A space or region.",
    "data": "Information used for analysis.",
    "goal": "Something you want to achieve.",
    "role": "A part or function someone has.",
    "adult": "A grown-up person.",
    "aware": "Knowing about something.",
    "brief": "Short in time or length.",
    "chart": "A visual display of information.",
    "create": "To make something new.",
    "factor": "One element that affects a result.",
    "method": "A way of doing something.",
    "period": "A length of time.",
    "policy": "A rule or plan of action.",
    "theory": "An explanation based on ideas or evidence.",
    "me": "A word people use to talk about themselves.",
    "hi": "A friendly greeting.",
    "no": "The opposite of yes.",
    "toy": "Children play with it.",
    "mom": "Another word for mother.",
    "dad": "Another word for father.",
    "egg": "A chicken can lay this.",
    "bus": "A large vehicle for many people.",
    "hat": "You wear it on your head.",
    "ball": "A round object used in games.",
    "bear": "A big furry animal.",
    "duck": "A bird that swims and says quack.",
    "frog": "A small green animal that jumps.",
    "milk": "A white drink.",
    "apple": "A red or green fruit.",
    "tiger": "A big striped animal.",
    "house": "A place where people live.",
    "rabbit": "An animal with long ears.",
    "cookie": "A sweet snack.",
    "banana": "A long yellow fruit.",
    "ad": "A short form of advertisement.",
    "hr": "Human Resources.",
    "it": "Information Technology.",
    "job": "Work that someone does for money.",
    "pay": "Money given for work.",
    "tax": "Money paid to the government.",
    "fee": "Money paid for a service.",
    "hire": "To give someone a job.",
    "desk": "A table used for work or study.",
    "form": "A document with blanks to fill in.",
    "reply": "To answer a message.",
    "train": "A vehicle that runs on tracks.",
    "order": "A request to buy something.",
    "office": "A place where people work.",
    "client": "A customer who receives a service.",
    "report": "A document giving information.",
    "budget": "A plan for money.",
    "market": "A place or system for buying and selling.",
    "travel": "To go from one place to another.",
    "notice": "An announcement or warning.",
}

# -----------------------------
# Helper Functions
# -----------------------------
def get_words(vocab_set, word_length):
    return sorted([w.lower() for w in VOCABULARY_SETS[vocab_set] if len(w) == word_length])


def get_words_by_lengths(vocab_set, word_lengths):
    return sorted([w.lower() for w in VOCABULARY_SETS[vocab_set] if len(w) in word_lengths])


def mask_word(word, difficulty):
    if difficulty == "Easy":
        if len(word) <= 2:
            return word[0] + "_"
        return word[0] + " " + " ".join(["_"] * (len(word) - 2)) + " " + word[-1]

    if difficulty == "Medium":
        chars = ["_"] * len(word)
        reveal_index = len(word) // 2
        chars[reveal_index] = word[reveal_index]
        return " ".join(chars)

    return " ".join(["_"] * len(word))


def initialize_guess_game(word):
    st.session_state.current_word = word
    st.session_state.answer_checked = False
    st.session_state.last_feedback = ""


def can_place_word(grid, word, row, col, direction):
    """Check whether a word can be placed with crossword-style crossing."""
    size = len(grid)
    dr, dc = (0, 1) if direction == "across" else (1, 0)
    end_row = row + dr * (len(word) - 1)
    end_col = col + dc * (len(word) - 1)

    if row < 0 or col < 0 or end_row >= size or end_col >= size:
        return False, 0

    # The cells before and after the word must be empty.
    before_r, before_c = row - dr, col - dc
    after_r, after_c = end_row + dr, end_col + dc
    if 0 <= before_r < size and 0 <= before_c < size and grid[before_r][before_c]:
        return False, 0
    if 0 <= after_r < size and 0 <= after_c < size and grid[after_r][after_c]:
        return False, 0

    intersections = 0
    for i, letter in enumerate(word):
        r, c = row + dr * i, col + dc * i
        current = grid[r][c]

        if current and current != letter:
            return False, 0
        if current == letter:
            intersections += 1

        # Non-crossing neighboring cells should be empty.
        if not current:
            if direction == "across":
                for nr in [r - 1, r + 1]:
                    if 0 <= nr < size and grid[nr][c]:
                        return False, 0
            else:
                for nc in [c - 1, c + 1]:
                    if 0 <= nc < size and grid[r][nc]:
                        return False, 0

    return True, intersections


def place_word(grid, word, row, col, direction):
    dr, dc = (0, 1) if direction == "across" else (1, 0)
    for i, letter in enumerate(word):
        grid[row + dr * i][col + dc * i] = letter


def generate_crossword_layout(words, size=15):
    """Generate a simple real crossword grid with overlapping words."""
    words = [w.lower() for w in words if w]
    words = sorted(set(words), key=lambda w: (-len(w), w))
    grid = [["" for _ in range(size)] for _ in range(size)]
    placements = []

    if not words:
        return grid, placements, []

    # Place the first word across in the center.
    first = words[0]
    start_row = size // 2
    start_col = max(0, (size - len(first)) // 2)
    place_word(grid, first, start_row, start_col, "across")
    placements.append({"word": first, "row": start_row, "col": start_col, "direction": "across"})
    placed_words = {first}

    for word in words[1:]:
        candidates = []
        for i, letter in enumerate(word):
            for r in range(size):
                for c in range(size):
                    if grid[r][c] == letter:
                        # If crossing an existing letter, use the opposite direction when possible.
                        for direction in ["down", "across"]:
                            dr, dc = (0, 1) if direction == "across" else (1, 0)
                            row = r - dr * i
                            col = c - dc * i
                            ok, intersections = can_place_word(grid, word, row, col, direction)
                            if ok and intersections > 0:
                                # Higher intersections and more central placements are preferred.
                                center_score = -abs(row - size // 2) - abs(col - size // 2)
                                candidates.append((intersections, center_score, row, col, direction))

        if candidates:
            candidates.sort(reverse=True)
            _, _, row, col, direction = candidates[0]
            place_word(grid, word, row, col, direction)
            placements.append({"word": word, "row": row, "col": col, "direction": direction})
            placed_words.add(word)

    unplaced = [w for w in words if w not in placed_words]
    return grid, placements, unplaced


def crop_grid(grid, placements, padding=1):
    filled = [(r, c) for r, row in enumerate(grid) for c, value in enumerate(row) if value]
    if not filled:
        return grid, placements, 0, 0

    min_r = max(0, min(r for r, _ in filled) - padding)
    max_r = min(len(grid) - 1, max(r for r, _ in filled) + padding)
    min_c = max(0, min(c for _, c in filled) - padding)
    max_c = min(len(grid[0]) - 1, max(c for _, c in filled) + padding)

    cropped = [row[min_c:max_c + 1] for row in grid[min_r:max_r + 1]]
    adjusted = []
    for p in placements:
        new_p = dict(p)
        new_p["row"] -= min_r
        new_p["col"] -= min_c
        adjusted.append(new_p)
    return cropped, adjusted, min_r, min_c


def clue_numbers(placements):
    starts = {}
    number = 1
    for p in sorted(placements, key=lambda item: (item["row"], item["col"])):
        key = (p["row"], p["col"])
        if key not in starts:
            starts[key] = number
            number += 1
        p["number"] = starts[key]
    return placements, starts


def draw_crossword_grid(words, show_answers=False):
    if not words:
        st.warning("선택한 조건에 맞는 단어가 없습니다.")
        return [], []

    # Try several random orders to increase the chance of intersections.
    best = None
    for _ in range(80):
        shuffled = words[:]
        random.shuffle(shuffled)
        grid, placements, unplaced = generate_crossword_layout(shuffled, size=15)
        score = len(placements) * 10 - len(unplaced)
        if best is None or score > best[0]:
            best = (score, grid, placements, unplaced)
        if len(unplaced) == 0 and len(placements) >= min(5, len(words)):
            break

    _, grid, placements, unplaced = best
    grid, placements, _, _ = crop_grid(grid, placements)
    placements, starts = clue_numbers(placements)

    st.markdown("<div class='mode-card'>", unsafe_allow_html=True)
    st.markdown("### 🧩 Crossword Puzzle")

    table_html = "<div style='overflow-x:auto; display:flex; justify-content:center;'><table class='cw-table'>"
    for r, row in enumerate(grid):
        table_html += "<tr>"
        for c, letter in enumerate(row):
            if letter:
                number = starts.get((r, c), "")
                display = letter.upper() if show_answers else ""
                table_html += f"<td class='cw-cell'><span class='cw-num'>{number}</span><span class='cw-letter'>{display}</span></td>"
            else:
                table_html += "<td class='cw-blank'></td>"
        table_html += "</tr>"
    table_html += "</table></div>"
    st.markdown(table_html, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    return placements, unplaced


def build_crossword_data(words):
    """Create and return a stable crossword layout for the current word list."""
    if not words:
        return [], [], {}, []

    best = None
    for _ in range(100):
        shuffled = words[:]
        random.shuffle(shuffled)
        grid, placements, unplaced = generate_crossword_layout(shuffled, size=15)
        score = len(placements) * 10 - len(unplaced)
        if best is None or score > best[0]:
            best = (score, grid, placements, unplaced)
        if len(unplaced) == 0 and len(placements) >= min(5, len(words)):
            break

    _, grid, placements, unplaced = best
    grid, placements, _, _ = crop_grid(grid, placements)
    placements, starts = clue_numbers(placements)
    return grid, placements, starts, unplaced


def render_crossword_grid(grid, starts, show_answers=False):
    """Render a crossword grid. Letters appear only when show_answers=True."""
    st.markdown("<div class='mode-card'>", unsafe_allow_html=True)
    st.markdown("### 🧩 Crossword Puzzle")

    table_html = "<div style='overflow-x:auto; display:flex; justify-content:center;'><table class='cw-table'>"
    for r, row in enumerate(grid):
        table_html += "<tr>"
        for c, letter in enumerate(row):
            if letter:
                number = starts.get((r, c), "")
                display = letter.upper() if show_answers else ""
                table_html += f"<td class='cw-cell'><span class='cw-num'>{number}</span><span class='cw-letter'>{display}</span></td>"
            else:
                table_html += "<td class='cw-blank'></td>"
        table_html += "</tr>"
    table_html += "</table></div>"
    st.markdown(table_html, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

def reset_score():
    st.session_state.score = 0
    st.session_state.total = 0


# -----------------------------
# Session State
# -----------------------------
if "score" not in st.session_state:
    st.session_state.score = 0
if "total" not in st.session_state:
    st.session_state.total = 0
if "current_word" not in st.session_state:
    st.session_state.current_word = ""
if "answer_checked" not in st.session_state:
    st.session_state.answer_checked = False
if "last_feedback" not in st.session_state:
    st.session_state.last_feedback = ""

# -----------------------------
# Header
# -----------------------------
st.markdown(
    """
    <div class="main-card">
        <div class="emoji-title">🦅 🧩 ✨</div>
        <div class="app-title">Vocabulary Puzzle Generator</div>
        <div class="app-desc">
            단어 길이별 <b>Guess the Word</b>, <b>Crossword Puzzle</b>를 만들어 보세요!<br>
            vocabulary set(<b>General Words, AWL Words, Children's Vocabulary, TOEIC Vocabulary</b>)
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# -----------------------------
# Sidebar Controls
# -----------------------------
with st.sidebar:
    st.header("🎮 Game Settings")

    mode = st.radio(
        "Puzzle Mode",
        ["Guess the Word", "Crossword Puzzle"],
        index=0,
    )

    vocab_set = st.selectbox(
        "Vocabulary Set",
        list(VOCABULARY_SETS.keys()),
    )

    if mode == "Guess the Word":
        word_length = st.selectbox(
            "Word Length",
            [2, 3, 4, 5, 6],
            index=2,
            help="Guess the Word는 한 번에 하나의 단어 길이로 연습합니다.",
        )
        selected_lengths = [word_length]
    else:
        selected_lengths = st.multiselect(
            "Word Lengths",
            [2, 3, 4, 5, 6],
            default=[2, 3, 4, 5, 6],
            help="Crossword Puzzle은 여러 단어 길이를 함께 선택할수록 겹치는 글자가 많아져 더 좋은 퍼즐을 만들 수 있습니다.",
        )
        if not selected_lengths:
            st.warning("Crossword Puzzle을 만들려면 단어 길이를 하나 이상 선택해 주세요.")
            selected_lengths = [3]
        word_length = selected_lengths[0]

    difficulty = st.radio(
        "Difficulty",
        ["Easy", "Medium", "Hard"],
        index=0,
        help="Guess the Word 모드에서 빈칸 난이도를 조절합니다.",
    )

    if mode == "Guess the Word":
        available_words = get_words(vocab_set, word_length)
        st.info(f"📚 선택 가능한 단어 수: {len(available_words)}개")
    else:
        available_words = get_words_by_lengths(vocab_set, selected_lengths)
        length_label = ", ".join(str(n) for n in sorted(selected_lengths))
        st.info(f"📚 선택 가능한 단어 수: {len(available_words)}개 | 선택 길이: {length_label} letters")

    if st.button("🔄 Reset Score"):
        reset_score()
        st.success("Score reset!")

# -----------------------------
# Main Content
# -----------------------------
if mode == "Guess the Word":
    available_words = get_words(vocab_set, word_length)
    length_display = f"{word_length} letters"
else:
    available_words = get_words_by_lengths(vocab_set, selected_lengths)
    length_display = ", ".join(str(n) for n in sorted(selected_lengths)) + " letters"

col1, col2, col3 = st.columns(3)
col1.metric("Vocabulary Set", vocab_set)
col2.metric("Word Length", length_display)
col3.metric("Available Words", len(available_words))

if not available_words:
    st.warning("선택한 Vocabulary Set과 Word Length에 맞는 단어가 없습니다. 다른 조건을 선택해 주세요.")
    st.stop()

if mode == "Guess the Word":
    st.markdown("<div class='mode-card'>", unsafe_allow_html=True)
    st.subheader("🦅 Guess the Word")

    if not st.session_state.current_word or len(st.session_state.current_word) != word_length or st.session_state.current_word not in available_words:
        initialize_guess_game(random.choice(available_words))

    masked = mask_word(st.session_state.current_word, difficulty)
    st.markdown(f"<div class='puzzle-box'>{masked.upper()}</div>", unsafe_allow_html=True)

    user_answer = st.text_input("✏️ 정답을 입력하세요", placeholder="Type the word here").strip().lower()

    b1, b2, b3 = st.columns(3)

    with b1:
        if st.button("✅ Check Answer"):
            if user_answer:
                st.session_state.total += 1
                st.session_state.answer_checked = True

                if user_answer == st.session_state.current_word:
                    st.session_state.score += 1
                    st.session_state.last_feedback = "정답입니다! 🎉"
                else:
                    st.session_state.last_feedback = "아쉬워요! 다시 생각해 보세요. 💭"
            else:
                st.session_state.last_feedback = "먼저 정답을 입력해 주세요."

    with b2:
        if st.button("💡 Hint"):
            hint = HINTS.get(st.session_state.current_word, "No hint available.")
            st.session_state.last_feedback = f"Hint: {hint}"

    with b3:
        if st.button("➡️ Next Word"):
            initialize_guess_game(random.choice(available_words))
            st.rerun()

    if st.session_state.last_feedback:
        if "정답" in st.session_state.last_feedback:
            st.success(st.session_state.last_feedback)
        elif "Hint" in st.session_state.last_feedback:
            st.info(st.session_state.last_feedback)
        else:
            st.warning(st.session_state.last_feedback)

    with st.expander("👀 정답 보기"):
        st.write(f"Answer: **{st.session_state.current_word.upper()}**")

    st.markdown(f"### 🏆 Score: {st.session_state.score} / {st.session_state.total}")
    st.markdown("</div>", unsafe_allow_html=True)

else:
    st.subheader("🧩 Crossword Puzzle")

    st.write("선택한 여러 단어 길이의 word list를 활용해 단어가 서로 겹치는 crossword-style puzzle을 만듭니다.")
    if len(available_words) < 3:
        st.warning("Crossword Puzzle을 만들려면 최소 3개의 단어가 필요합니다. 단어 길이를 더 선택해 주세요.")
        st.stop()

    selected_count = st.slider(
        "퍼즐에 사용할 단어 수",
        min_value=3,
        max_value=min(8, len(available_words)),
        value=min(5, len(available_words))
    )

    # Generate and store a stable crossword layout.
    if st.button("✨ Generate Crossword Puzzle"):
        st.session_state.crossword_words = random.sample(available_words, selected_count)
        grid, placements, starts, unplaced = build_crossword_data(st.session_state.crossword_words)
        st.session_state.crossword_grid = grid
        st.session_state.crossword_placements = placements
        st.session_state.crossword_starts = starts
        st.session_state.crossword_unplaced = unplaced
        st.session_state.crossword_feedback = ""

    if (
        "crossword_words" not in st.session_state
        or not st.session_state.crossword_words
        or any(word not in available_words for word in st.session_state.crossword_words)
        or len(st.session_state.crossword_words) != selected_count
    ):
        st.session_state.crossword_words = random.sample(available_words, selected_count)
        grid, placements, starts, unplaced = build_crossword_data(st.session_state.crossword_words)
        st.session_state.crossword_grid = grid
        st.session_state.crossword_placements = placements
        st.session_state.crossword_starts = starts
        st.session_state.crossword_unplaced = unplaced
        st.session_state.crossword_feedback = ""

    show_answers = st.toggle("👀 정답 보기", value=False)
    render_crossword_grid(
        st.session_state.crossword_grid,
        st.session_state.crossword_starts,
        show_answers=show_answers
    )

    placements = st.session_state.crossword_placements
    unplaced = st.session_state.crossword_unplaced

    st.markdown("### 💡 Clues & Answers")
    st.caption("힌트를 보고 Across / Down 번호에 맞는 단어를 입력한 뒤 채점해 보세요.")

    across = [p for p in placements if p["direction"] == "across"]
    down = [p for p in placements if p["direction"] == "down"]

    answer_inputs = {}

    clue_col1, clue_col2 = st.columns(2)

    with clue_col1:
        st.markdown("**Across**")
        if across:
            for p in sorted(across, key=lambda x: x["number"]):
                st.write(f"{p['number']}. {HINTS.get(p['word'], 'No hint available.')} ({len(p['word'])} letters)")
                answer_inputs[p["word"] + "_across_" + str(p["number"])] = st.text_input(
                    f"Across {p['number']} answer",
                    key=f"across_{p['number']}_{p['word']}",
                    placeholder="Type your answer"
                ).strip().lower()
        else:
            st.write("No across words.")

    with clue_col2:
        st.markdown("**Down**")
        if down:
            for p in sorted(down, key=lambda x: x["number"]):
                st.write(f"{p['number']}. {HINTS.get(p['word'], 'No hint available.')} ({len(p['word'])} letters)")
                answer_inputs[p["word"] + "_down_" + str(p["number"])] = st.text_input(
                    f"Down {p['number']} answer",
                    key=f"down_{p['number']}_{p['word']}",
                    placeholder="Type your answer"
                ).strip().lower()
        else:
            st.write("No down words.")

    c1, c2 = st.columns(2)
    with c1:
        if st.button("✅ Check Crossword Answers"):
            correct = 0
            total_answers = len(placements)
            wrong_items = []

            for p in placements:
                input_key = p["word"] + "_" + p["direction"] + "_" + str(p["number"])
                user_input = answer_inputs.get(input_key, "")
                if user_input == p["word"]:
                    correct += 1
                else:
                    wrong_items.append(f"{p['number']} {p['direction'].title()}")

            st.session_state.crossword_feedback = {
                "correct": correct,
                "total": total_answers,
                "wrong_items": wrong_items
            }

    with c2:
        if st.button("🧹 Clear Crossword Answers"):
            # Streamlit text_input values are tied to widget keys, so regenerate puzzle to clear cleanly.
            st.session_state.crossword_words = random.sample(available_words, selected_count)
            grid, placements, starts, unplaced = build_crossword_data(st.session_state.crossword_words)
            st.session_state.crossword_grid = grid
            st.session_state.crossword_placements = placements
            st.session_state.crossword_starts = starts
            st.session_state.crossword_unplaced = unplaced
            st.session_state.crossword_feedback = ""
            st.rerun()

    feedback = st.session_state.get("crossword_feedback", "")
    if isinstance(feedback, dict):
        correct = feedback["correct"]
        total_answers = feedback["total"]
        st.markdown(f"### 🏆 Crossword Score: {correct} / {total_answers}")

        if correct == total_answers:
            st.success("모두 정답입니다! 🎉")
        else:
            st.warning("다시 확인해 볼 번호: " + ", ".join(feedback["wrong_items"]))

    if unplaced:
        st.warning("일부 단어는 겹치는 글자가 부족해서 이번 퍼즐에 배치되지 않았어요: " + ", ".join(w.upper() for w in unplaced))

    with st.expander("📚 Answer Word List"):
        placed_words = [f"{p['number']} {p['direction'].title()}: {p['word'].upper()}" for p in sorted(placements, key=lambda x: (x["number"], x["direction"]))]
        st.write(", ".join(placed_words))


st.markdown(
    """
    <p class="small-note" style="text-align:center; margin-top: 28px;">
    🧩 This app uses pre-registered vocabulary sets for vocabulary learning practice.
    </p>
    """,
    unsafe_allow_html=True,
)
