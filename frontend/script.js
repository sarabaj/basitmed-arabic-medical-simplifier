const API_BASE = window.BASITMED_API_BASE || "http://localhost:8000";

const inputText = document.getElementById("inputText");
const reportType = document.getElementById("reportType");
const simplifyBtn = document.getElementById("simplifyBtn");
const sampleBtn = document.getElementById("sampleBtn");
const statusMsg = document.getElementById("statusMsg");

const resultsSection = document.getElementById("resultsSection");
const simplifiedTextEl = document.getElementById("simplifiedText");
const termsTableBody = document.getElementById("termsTableBody");
const noTermsMsg = document.getElementById("noTermsMsg");
const modeNote = document.getElementById("modeNote");

const originalBar = document.getElementById("originalBar");
const simplifiedBar = document.getElementById("simplifiedBar");
const originalScoreText = document.getElementById("originalScoreText");
const simplifiedScoreText = document.getElementById("simplifiedScoreText");

const speakBtn = document.getElementById("speakBtn");

const SAMPLE_TEXT =
  "ارتفاع ضغط الدم قد يؤدي إلى مضاعفات قلبية وكلوية في حال عدم الالتزام بالعلاج.";

sampleBtn.addEventListener("click", () => {
  inputText.value = SAMPLE_TEXT;
});

simplifyBtn.addEventListener("click", async () => {
  const text = inputText.value.trim();
  if (!text) {
    statusMsg.textContent = "الرجاء إدخال نص طبي أولاً.";
    return;
  }

  statusMsg.textContent = "";
  simplifyBtn.disabled = true;
  simplifyBtn.textContent = "جارٍ التبسيط...";

  try {
    const res = await fetch(`${API_BASE}/api/simplify`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text, report_type: reportType.value }),
    });

    if (!res.ok) throw new Error("فشل الاتصال بالخادم");

    const data = await res.json();
    renderResults(data);
  } catch (err) {
    statusMsg.textContent =
      "تعذر الاتصال بالخادم. تأكدي أن الـ backend يعمل على المنفذ 8000.";
    console.error(err);
  } finally {
    simplifyBtn.disabled = false;
    simplifyBtn.textContent = "بسّط النص";
  }
});

function renderResults(data) {
  resultsSection.classList.remove("hidden");

  simplifiedTextEl.textContent = data.simplified_text || "—";

  originalBar.style.width = `${data.original_score}%`;
  simplifiedBar.style.width = `${data.simplified_score}%`;
  originalScoreText.textContent = `${data.original_score} — ${data.original_label}`;
  simplifiedScoreText.textContent = `${data.simplified_score} — ${data.simplified_label}`;

  termsTableBody.innerHTML = "";
  if (data.terms && data.terms.length > 0) {
    noTermsMsg.classList.add("hidden");
    data.terms.forEach((t) => {
      const tr = document.createElement("tr");
      const termTd = document.createElement("td");
      const explTd = document.createElement("td");
      termTd.textContent = t.term;
      explTd.textContent = t.explanation;
      tr.appendChild(termTd);
      tr.appendChild(explTd);
      termsTableBody.appendChild(tr);
    });
  } else {
    noTermsMsg.classList.remove("hidden");
  }

  modeNote.textContent =
    data.mode === "ai"
      ? "تم التبسيط باستخدام الذكاء الاصطناعي"
      : "تم التبسيط باستخدام قاموس المصطلحات المحلي (وضع بدون اتصال بالذكاء الاصطناعي)";
}

speakBtn.addEventListener("click", () => {
  const text = simplifiedTextEl.textContent.trim();
  if (!text) return;

  if (!("speechSynthesis" in window)) {
    statusMsg.textContent = "المتصفح لا يدعم خاصية القراءة الصوتية.";
    return;
  }

  window.speechSynthesis.cancel();
  const utterance = new SpeechSynthesisUtterance(text);
  utterance.lang = "ar-SA";
  utterance.rate = 0.95;

  const voices = window.speechSynthesis.getVoices();
  const arabicVoice = voices.find((v) => v.lang && v.lang.startsWith("ar"));
  if (arabicVoice) utterance.voice = arabicVoice;

  window.speechSynthesis.speak(utterance);
});
