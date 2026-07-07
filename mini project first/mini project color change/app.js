/* ==========================================
   ELECTION PULSE — JavaScript App Logic
   Mirrors the Python election_analysis_beginner.py
   ========================================== */

// ── CONSTANTS ── (matching Python constants)
const CANDIDATE_A = "Candidate A";
const CANDIDATE_B = "Candidate B";

const POSITIVE_WORDS = [
  "love", "great", "best", "happy", "brilliant",
  "outstanding", "wonderful", "incredible", "thrilled",
  "proud", "impressive", "honest", "bold", "refreshing",
  "excit", "win", "good", "amazing", "wisdom"
];

const NEGATIVE_WORDS = [
  "terrible", "hate", "worst", "disgusted", "fail",
  "corrupt", "bad", "lies", "broken", "miserable",
  "disgust", "unhappy", "ignored"
];

const SAMPLE_TWEETS = `I love the new policies announced by candidate A! #Election2024 #Vote
Candidate B is terrible and has no real plans #Election2024
Really happy with the manifesto of candidate A, great vision! #Election
Disgusted by the corruption in candidate B's party #Vote2024
Candidate A is the best choice for the future of our country
Candidate B gives an amazing speech today! Impressed! #Election2024
I hate how candidate A ignores environmental issues #ClimateVote
Candidate B finally addresses unemployment, brilliant move! #Jobs
The rally for candidate A was incredible, huge crowd #MAGA #Election
Candidate B's healthcare proposal is outstanding #HealthFirst
Not happy with candidate A's tax plans at all #Election2024
Neutral about this election, both candidates have pros and cons
Candidate A wins my vote for strong economic leadership #Economy
Candidate B is the worst politician I have ever seen #Fail
Great speech by candidate A on education reform #Education
Both candidates are equally bad, I may not vote at all
Candidate B's foreign policy ideas are refreshing and bold
I am absolutely thrilled by candidate A's performance in the debate
Candidate B failed miserably in the debate last night
Proud to vote for candidate A, change is coming! #VoteForChange
Candidate B's new energy plan excites me #GreenEnergy
Disgusted by candidate A's stance on immigration
Candidate B is honest and transparent, rare in politics
The election needs more people like candidate A #Leadership
Candidate B is just another corrupt politician
Candidate A's vision for the economy is exactly what we need
Can't stand candidate B's lies and broken promises
Both parties are the same, nothing will change after this election
Candidate A has the experience and wisdom to lead us
Candidate B's social media presence is impressive and engaging`;

// ── PYTHON MIRROR FUNCTIONS ──

/** Step 3: Clean a tweet (mirrors clean_tweet) */
function cleanTweet(text) {
  text = text.toLowerCase().trim();
  const words = text.split(/\s+/);
  const cleaned = words.map(w => w.startsWith("#") ? w.slice(1) : w);
  return cleaned.join(" ");
}

/** Step 4: Get sentiment (mirrors get_sentiment) */
function getSentiment(cleanText) {
  const words = cleanText.split(/\s+/);
  let score = 0;
  for (const word of words) {
    // partial match for words like "excit" matching "exciting"
    const matched = POSITIVE_WORDS.some(pw => word === pw || word.startsWith(pw));
    if (matched) {
      score += 1;
    } else if (NEGATIVE_WORDS.some(nw => word === nw || word.startsWith(nw))) {
      score -= 1;
    }
  }
  if (score > 0)  return { score, label: "Positive" };
  if (score < 0)  return { score, label: "Negative" };
  return { score, label: "Neutral" };
}

/** Step 2: Load tweets (mirrors load_tweets) */
function loadTweets(rawText) {
  const lines = rawText.split("\n");
  const tweets = [];
  for (let line of lines) {
    line = line.trim();
    if (!line) continue;
    const lower = line.toLowerCase();
    let candidate;
    if (lower.includes("candidate a")) candidate = CANDIDATE_A;
    else if (lower.includes("candidate b")) candidate = CANDIDATE_B;
    else candidate = "General";
    tweets.push({ original: line, candidate });
  }
  return tweets;
}

/** Step 5: Count sentiments (mirrors count_sentiments) */
function countSentiments(results, candidate) {
  let positive = 0, negative = 0, neutral = 0;
  for (const r of results) {
    if (r.candidate === candidate) {
      if (r.sentiment === "Positive") positive++;
      else if (r.sentiment === "Negative") negative++;
      else neutral++;
    }
  }
  return { positive, negative, neutral };
}

/** Step 6: Find winner (mirrors find_winner) */
function findWinner(posA, negA, posB, negB) {
  const scoreA = posA - negA;
  const scoreB = posB - negB;
  if (scoreA > scoreB) return { winner: CANDIDATE_A, wScore: scoreA, lScore: scoreB };
  if (scoreB > scoreA) return { winner: CANDIDATE_B, wScore: scoreB, lScore: scoreA };
  return { winner: "Tie", wScore: scoreA, lScore: scoreB };
}

/** Step 7: Build report text (mirrors save_report) */
function buildReport(analysis) {
  const { results, posA, negA, neuA, posB, negB, neuB, winner, wScore, lScore } = analysis;
  const lines = [];
  lines.push("=" .repeat(55));
  lines.push("  ONLINE ELECTION OPINION ANALYSIS — BEGINNER VERSION");
  lines.push("=" .repeat(55));
  lines.push("");

  for (const [name, pos, neg, neu] of [
    [CANDIDATE_A, posA, negA, neuA],
    [CANDIDATE_B, posB, negB, neuB]
  ]) {
    const net = pos - neg;
    lines.push(`--- ${name} ---`);
    lines.push(`Positive Tweets : ${pos}`);
    lines.push(`Negative Tweets : ${neg}`);
    lines.push(`Neutral  Tweets : ${neu}`);
    lines.push(`Net Score       : ${net}`);
    lines.push("");
  }

  lines.push("=" .repeat(55));
  lines.push(`PREDICTED WINNER: ${winner}  (Net: ${wScore} vs ${lScore})`);
  lines.push("=" .repeat(55));
  lines.push("");
  lines.push("--- Tweet Details ---");
  for (const r of results) {
    lines.push(`[${r.candidate}] [${r.sentiment}] (score:${r.score}) ${r.original}`);
  }
  return lines.join("\n");
}

// ── MAIN ANALYSIS ──
function runAnalysis() {
  const rawText = document.getElementById("tweet-input").value;
  const rawTweets = loadTweets(rawText);

  if (!rawTweets.length) {
    alert("⚠️  No tweets found. Please enter at least one tweet.");
    return;
  }

  // Clean & analyse
  const results = rawTweets.map(t => {
    const clean = cleanTweet(t.original);
    const { score, label } = getSentiment(clean);
    return { original: t.original, candidate: t.candidate, score, sentiment: label };
  });

  const { positive: posA, negative: negA, neutral: neuA } = countSentiments(results, CANDIDATE_A);
  const { positive: posB, negative: negB, neutral: neuB } = countSentiments(results, CANDIDATE_B);
  const { winner, wScore, lScore } = findWinner(posA, negA, posB, negB);

  const analysis = { results, posA, negA, neuA, posB, negB, neuB, winner, wScore, lScore };

  // Store for download
  window._lastAnalysis = analysis;
  window._lastReport = buildReport(analysis);

  renderResults(analysis);
}

// ── RENDER ──
function renderResults(a) {
  const { results, posA, negA, neuA, posB, negB, neuB, winner, wScore, lScore } = a;

  // Show section
  const section = document.getElementById("results-section");
  section.classList.remove("hidden");
  section.scrollIntoView({ behavior: "smooth", block: "start" });

  // Winner banner
  const winnerName = document.getElementById("winner-name");
  const winnerScores = document.getElementById("winner-scores");
  const banner = document.getElementById("winner-banner");
  winnerName.textContent = winner;
  winnerScores.textContent = `Net Score: ${wScore} vs ${lScore}`;

  if (winner === CANDIDATE_A) {
    banner.style.borderColor = "rgba(99,132,255,.5)";
    winnerName.style.background = "linear-gradient(90deg,#6384ff,#a084ff)";
  } else if (winner === CANDIDATE_B) {
    banner.style.borderColor = "rgba(255,107,168,.5)";
    winnerName.style.background = "linear-gradient(90deg,#ff6ba8,#ff9051)";
  } else {
    banner.style.borderColor = "rgba(48,217,136,.5)";
    winnerName.style.background = "linear-gradient(90deg,#30d988,#00b86b)";
  }
  winnerName.style.webkitBackgroundClip = "text";
  winnerName.style.webkitTextFillColor = "transparent";

  // Net scores
  const netA = posA - negA, netB = posB - negB;
  const netAEl = document.getElementById("net-a");
  const netBEl = document.getElementById("net-b");
  netAEl.textContent = (netA >= 0 ? "+" : "") + netA;
  netAEl.style.color = netA >= 0 ? "var(--positive)" : "var(--negative)";
  netAEl.style.background = netA >= 0 ? "rgba(48,217,136,.12)" : "rgba(255,92,114,.12)";
  netBEl.textContent = (netB >= 0 ? "+" : "") + netB;
  netBEl.style.color = netB >= 0 ? "var(--positive)" : "var(--negative)";
  netBEl.style.background = netB >= 0 ? "rgba(48,217,136,.12)" : "rgba(255,92,114,.12)";

  // Sentiment bars
  const totalA = posA + negA + neuA || 1;
  const totalB = posB + negB + neuB || 1;
  setBar("bar-pos-a", "cnt-pos-a", posA, totalA);
  setBar("bar-neg-a", "cnt-neg-a", negA, totalA);
  setBar("bar-neu-a", "cnt-neu-a", neuA, totalA);
  setBar("bar-pos-b", "cnt-pos-b", posB, totalB);
  setBar("bar-neg-b", "cnt-neg-b", negB, totalB);
  setBar("bar-neu-b", "cnt-neu-b", neuB, totalB);

  // Donut charts
  setTimeout(() => {
    drawDonut("donut-a", posA, negA, neuA);
    drawDonut("donut-b", posB, negB, neuB);
  }, 200);

  // Bar chart
  const maxNet = Math.max(Math.abs(netA), Math.abs(netB), 1);
  setTimeout(() => {
    document.getElementById("bc-bar-a").style.height = (Math.abs(netA) / maxNet * 100) + "%";
    document.getElementById("bc-bar-b").style.height = (Math.abs(netB) / maxNet * 100) + "%";
  }, 100);
  document.getElementById("bc-val-a").textContent = (netA >= 0 ? "+" : "") + netA;
  document.getElementById("bc-val-b").textContent = (netB >= 0 ? "+" : "") + netB;

  // Tweet log
  renderTweetList(results, "all");

  // Highlight winning card
  document.getElementById("card-a").style.borderColor =
    winner === CANDIDATE_A ? "rgba(99,132,255,.6)" : "";
  document.getElementById("card-b").style.borderColor =
    winner === CANDIDATE_B ? "rgba(255,107,168,.6)" : "";
}

function setBar(barId, cntId, count, total) {
  setTimeout(() => {
    document.getElementById(barId).style.width = ((count / total) * 100) + "%";
  }, 100);
  document.getElementById(cntId).textContent = count;
}

function drawDonut(canvasId, pos, neg, neu) {
  const canvas = document.getElementById(canvasId);
  const ctx = canvas.getContext("2d");
  const total = pos + neg + neu || 1;
  const cx = canvas.width / 2, cy = canvas.height / 2, r = 44, inner = 26;

  ctx.clearRect(0, 0, canvas.width, canvas.height);
  const slices = [
    { val: pos, color: "#30d988" },
    { val: neg, color: "#ff5c72" },
    { val: neu, color: "#ffca56" }
  ];

  let start = -Math.PI / 2;
  for (const { val, color } of slices) {
    if (!val) continue;
    const angle = (val / total) * Math.PI * 2;
    ctx.beginPath();
    ctx.moveTo(cx, cy);
    ctx.arc(cx, cy, r, start, start + angle);
    ctx.closePath();
    ctx.fillStyle = color;
    ctx.fill();
    start += angle;
  }

  // Inner circle cutout
  ctx.beginPath();
  ctx.arc(cx, cy, inner, 0, Math.PI * 2);
  ctx.fillStyle = getComputedStyle(document.documentElement)
    .getPropertyValue("--surface") || "#0f1623";
  ctx.fill();

  // Center text
  ctx.fillStyle = "#e4e9f5";
  ctx.textAlign = "center";
  ctx.font = "bold 14px Outfit, sans-serif";
  ctx.fillText(total, cx, cy + 5);
}

function renderTweetList(results, filter) {
  const list = document.getElementById("tweet-list");
  list.innerHTML = "";

  const filtered = filter === "all"
    ? results
    : results.filter(r => r.candidate === filter);

  if (!filtered.length) {
    list.innerHTML = `<p style="color:var(--text-muted);text-align:center;padding:24px;">No tweets found for this filter.</p>`;
    return;
  }

  filtered.forEach((r, i) => {
    const item = document.createElement("div");
    item.className = "tweet-item";
    item.style.animationDelay = `${i * 0.04}s`;

    const emoji = r.sentiment === "Positive" ? "😊"
                : r.sentiment === "Negative" ? "😠" : "😐";

    const candClass = r.candidate === CANDIDATE_A ? "meta-cand-a"
                    : r.candidate === CANDIDATE_B ? "meta-cand-b" : "meta-general";
    const sentClass = r.sentiment === "Positive" ? "meta-pos"
                    : r.sentiment === "Negative" ? "meta-neg" : "meta-neu";

    item.innerHTML = `
      <div class="tweet-emoji">${emoji}</div>
      <div class="tweet-body">
        <p class="tweet-text">${escapeHtml(r.original)}</p>
        <div class="tweet-meta">
          <span class="${candClass}">${r.candidate}</span>
          <span class="${sentClass}">${r.sentiment}</span>
          <span class="meta-score">score: ${r.score >= 0 ? "+" : ""}${r.score}</span>
        </div>
      </div>`;
    list.appendChild(item);
  });
}

function escapeHtml(str) {
  return str.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");
}

// ── TWEET COUNTER ──
function updateCounter() {
  const lines = document.getElementById("tweet-input").value
    .split("\n").filter(l => l.trim().length > 0);
  document.getElementById("tweet-count").textContent =
    `${lines.length} tweet${lines.length !== 1 ? "s" : ""} detected`;
}

// ── PARTICLES ──
function spawnParticles() {
  const container = document.getElementById("particles");
  const colors = ["#6384ff","#ff6ba8","#30d988","#ffca56","#a084ff"];
  for (let i = 0; i < 28; i++) {
    const p = document.createElement("div");
    p.className = "particle";
    const size = Math.random() * 4 + 2;
    p.style.cssText = `
      width:${size}px; height:${size}px;
      left:${Math.random() * 100}%;
      background:${colors[Math.floor(Math.random() * colors.length)]};
      animation-duration:${Math.random() * 14 + 10}s;
      animation-delay:${Math.random() * 10}s;
    `;
    container.appendChild(p);
  }
}

// ── EVENT LISTENERS ──
document.addEventListener("DOMContentLoaded", () => {
  spawnParticles();

  const textarea = document.getElementById("tweet-input");
  textarea.addEventListener("input", updateCounter);

  // Load sample
  document.getElementById("btn-load-sample").addEventListener("click", () => {
    textarea.value = SAMPLE_TWEETS;
    updateCounter();
  });

  // Clear
  document.getElementById("btn-clear").addEventListener("click", () => {
    textarea.value = "";
    updateCounter();
    document.getElementById("results-section").classList.add("hidden");
  });

  // File upload
  document.getElementById("file-upload").addEventListener("change", (e) => {
    const file = e.target.files[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = (evt) => {
      textarea.value = evt.target.result;
      updateCounter();
    };
    reader.readAsText(file);
    e.target.value = ""; // reset
  });

  // Analyse
  document.getElementById("btn-analyse").addEventListener("click", runAnalysis);

  // Filter tabs
  document.querySelectorAll(".filter-btn").forEach(btn => {
    btn.addEventListener("click", () => {
      document.querySelectorAll(".filter-btn").forEach(b => b.classList.remove("active"));
      btn.classList.add("active");
      if (window._lastAnalysis) {
        renderTweetList(window._lastAnalysis.results, btn.dataset.filter);
      }
    });
  });

  // Download
  document.getElementById("btn-download").addEventListener("click", () => {
    if (!window._lastReport) return;
    const blob = new Blob([window._lastReport], { type: "text/plain" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = "analysis_report.txt";
    a.click();
    URL.revokeObjectURL(url);
  });

  // Re-analyse
  document.getElementById("btn-reanalyse").addEventListener("click", () => {
    document.getElementById("results-section").classList.add("hidden");
    document.getElementById("input-section").scrollIntoView({ behavior: "smooth" });
  });

  // Allow Ctrl+Enter to run analysis
  textarea.addEventListener("keydown", (e) => {
    if (e.ctrlKey && e.key === "Enter") runAnalysis();
  });
});
