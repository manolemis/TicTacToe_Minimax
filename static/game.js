const cells = [...document.querySelectorAll(".cell")];
const statusPanel = document.querySelector("#status");
const statusText = document.querySelector("#status-text");
const humanChip = document.querySelector("#human-chip");
const aiChip = document.querySelector("#ai-chip");
const newGameButton = document.querySelector("#new-game");

let game = { board: Array(9).fill(" "), status: "playing" };
let busy = false;

const winningLines = [
  [0, 1, 2], [3, 4, 5], [6, 7, 8],
  [0, 3, 6], [1, 4, 7], [2, 5, 8],
  [0, 4, 8], [2, 4, 6],
];

function winningLine() {
  return winningLines.find(([a, b, c]) =>
    game.board[a] !== " " && game.board[a] === game.board[b] && game.board[b] === game.board[c]
  );
}

function render() {
  const line = winningLine();
  const isFinished = game.status !== "playing";
  cells.forEach((cell, index) => {
    const mark = game.board[index];
    cell.textContent = mark === " " ? "" : mark;
    cell.classList.toggle("mark-o", mark === "O");
    cell.classList.toggle("winning", Boolean(line && line.includes(index)));
    cell.disabled = busy || isFinished || mark !== " ";
    cell.setAttribute("aria-label", mark === " " ? `Empty square ${index + 1}` : `Square ${index + 1}: ${mark}`);
  });

  statusPanel.dataset.state = game.status;
  humanChip.classList.toggle("active", !busy && game.status === "playing");
  aiChip.classList.toggle("active", busy);

  if (busy) {
    statusText.textContent = "Minimax is choosing a move…";
  } else if (game.status === "human_won") {
    statusText.textContent = "You win! Great move.";
  } else if (game.status === "ai_won") {
    statusText.textContent = "Minimax wins this round.";
  } else if (game.status === "draw") {
    statusText.textContent = "It's a draw — the AI played perfectly.";
  } else {
    statusText.textContent = "Your turn. Choose a square.";
  }
}

async function postJson(url, body = {}) {
  const response = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  const data = await response.json();
  if (!response.ok) {
    const detail = typeof data.detail === "string" ? data.detail : data.error;
    throw new Error(detail || "The request could not be completed.");
  }
  return data;
}

async function play(cell) {
  if (busy || game.status !== "playing" || game.board[cell] !== " ") return;
  busy = true;
  render();
  try {
    game = await postJson("/api/move", { cell });
  } catch (error) {
    statusText.textContent = error.message;
  } finally {
    busy = false;
    render();
  }
}

cells.forEach((cell) => cell.addEventListener("click", () => play(Number(cell.dataset.cell))));

newGameButton.addEventListener("click", async () => {
  if (busy) return;
  busy = true;
  render();
  try {
    game = await postJson("/api/new");
  } catch (error) {
    statusText.textContent = error.message;
  } finally {
    busy = false;
    render();
  }
});

async function loadGame() {
  try {
    const response = await fetch("/api/game");
    if (!response.ok) throw new Error("Could not load the game.");
    game = await response.json();
  } catch (error) {
    statusText.textContent = error.message;
  }
  render();
}

loadGame();
