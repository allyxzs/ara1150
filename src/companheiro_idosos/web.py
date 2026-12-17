"""Trilingual cozy-house page (EN default, PT, ES), large readable text.

Amber on deep green; the hero is a little house with glowing windows.
Reminders are generic only — the page says so, in all three languages.
"""

import json

I18N = {
    "en": {
        "title": "Elder Companion",
        "subtitle": "A cozy home for the day: routines, gentle reminders and time for people — in big, friendly letters.",
        "today": "Today's routine",
        "nextUp": "Next up",
        "inMinutes": "in {n} minutes",
        "noNext": "All done for today. Rest well!",
        "done": "Done",
        "addReminder": "Add a gentle reminder",
        "time": "Time",
        "reminderTitle": "What to remember",
        "placeholderTitle": "e.g. Drink a glass of water",
        "category": "Kind",
        "add": "Add to today",
        "genericNote": "Reminders here are generic on purpose: never write medication doses — what and how much to take is only for the prescribing professional.",
        "coverage": "The day at a glance",
        "suggestions": "Gentle suggestions",
        "sug_fewer_than_3_meals": "Fewer than 3 meals planned — consider adding one",
        "sug_no_social_time": "No social time planned — a call or visit brightens the day",
        "sug_no_gentle_activity": "No gentle activity planned — a short walk, as tolerated",
        "sug_no_rest_block": "No rest block planned — pauses matter too",
        "sug_no_hygiene_block": "No hygiene block planned",
        "cat_wake": "Wake up", "cat_meal": "Meal", "cat_hygiene": "Hygiene",
        "cat_activity": "Gentle activity", "cat_social": "People & joy",
        "cat_rest": "Rest", "cat_appointment": "Appointment",
        "cat_medication_reminder": "Medication reminder (generic)",
        "cat_other": "Other",
        "awake": "Awake",
        "itemsToday": "moments in the day",
        "loadDemo": "Reload fictional demo",
        "error": "Something went wrong: ",
        "limits": "Honest limits: this organizes routines and generic reminders only. It does not set medication doses or prescriptions, monitor health, detect emergencies or call anyone, and never replaces family, caregivers or health professionals.",
        "localNote": "Local and private · 127.0.0.1:11500 · nothing leaves this machine",
    },
    "pt": {
        "title": "Companheiro de Idosos",
        "subtitle": "Uma casa acolhedora para o dia: rotinas, lembretes gentis e tempo para pessoas — em letras grandes e amigáveis.",
        "today": "Rotina de hoje",
        "nextUp": "A seguir",
        "inMinutes": "em {n} minutos",
        "noNext": "Tudo feito por hoje. Descanse bem!",
        "done": "Feito",
        "addReminder": "Adicionar um lembrete gentil",
        "time": "Horário",
        "reminderTitle": "O que lembrar",
        "placeholderTitle": "ex.: Beber um copo de água",
        "category": "Tipo",
        "add": "Adicionar ao dia",
        "genericNote": "Os lembretes aqui são genéricos de propósito: nunca escreva doses de remédio — o que tomar e quanto é só com o profissional que prescreveu.",
        "coverage": "O dia num olhar",
        "suggestions": "Sugestões gentis",
        "sug_fewer_than_3_meals": "Menos de 3 refeições planejadas — considere adicionar uma",
        "sug_no_social_time": "Nenhum momento social planejado — uma ligação ou visita alegra o dia",
        "sug_no_gentle_activity": "Nenhuma atividade leve planejada — uma caminhada curta, conforme tolerado",
        "sug_no_rest_block": "Nenhum bloco de descanso planejado — pausas também importam",
        "sug_no_hygiene_block": "Nenhum bloco de higiene planejado",
        "cat_wake": "Acordar", "cat_meal": "Refeição", "cat_hygiene": "Higiene",
        "cat_activity": "Atividade leve", "cat_social": "Pessoas e alegria",
        "cat_rest": "Descanso", "cat_appointment": "Compromisso",
        "cat_medication_reminder": "Lembrete de medicação (genérico)",
        "cat_other": "Outro",
        "awake": "Acordado(a)",
        "itemsToday": "momentos no dia",
        "loadDemo": "Recarregar demo fictícia",
        "error": "Algo deu errado: ",
        "limits": "Limites honestos: isto só organiza rotinas e lembretes genéricos. Não define doses nem prescrições, não monitora a saúde, não detecta emergências nem chama ninguém, e nunca substitui família, cuidadores ou profissionais de saúde.",
        "localNote": "Local e privado · 127.0.0.1:11500 · nada sai desta máquina",
    },
    "es": {
        "title": "Compañero de Mayores",
        "subtitle": "Una casa acogedora para el día: rutinas, recordatorios amables y tiempo para la gente — en letras grandes y amigables.",
        "today": "Rutina de hoy",
        "nextUp": "A continuación",
        "inMinutes": "en {n} minutos",
        "noNext": "Todo hecho por hoy. ¡A descansar!",
        "done": "Hecho",
        "addReminder": "Añadir un recordatorio amable",
        "time": "Hora",
        "reminderTitle": "Qué recordar",
        "placeholderTitle": "ej.: Beber un vaso de agua",
        "category": "Tipo",
        "add": "Añadir al día",
        "genericNote": "Los recordatorios aquí son genéricos a propósito: nunca escribas dosis de medicamentos — qué tomar y cuánto es solo del profesional que lo recetó.",
        "coverage": "El día de un vistazo",
        "suggestions": "Sugerencias amables",
        "sug_fewer_than_3_meals": "Menos de 3 comidas planificadas — considera añadir una",
        "sug_no_social_time": "Sin tiempo social planificado — una llamada o visita alegra el día",
        "sug_no_gentle_activity": "Sin actividad suave planificada — un paseo corto, según se tolere",
        "sug_no_rest_block": "Sin bloque de descanso planificado — las pausas también importan",
        "sug_no_hygiene_block": "Sin bloque de higiene planificado",
        "cat_wake": "Despertar", "cat_meal": "Comida", "cat_hygiene": "Higiene",
        "cat_activity": "Actividad suave", "cat_social": "Gente y alegría",
        "cat_rest": "Descanso", "cat_appointment": "Cita",
        "cat_medication_reminder": "Recordatorio de medicación (genérico)",
        "cat_other": "Otro",
        "awake": "Despierto(a)",
        "itemsToday": "momentos en el día",
        "loadDemo": "Recargar demo ficticia",
        "error": "Algo salió mal: ",
        "limits": "Límites honestos: esto solo organiza rutinas y recordatorios genéricos. No define dosis ni recetas, no vigila la salud, no detecta emergencias ni llama a nadie, y nunca sustituye a la familia, los cuidadores o los profesionales de salud.",
        "localNote": "Local y privado · 127.0.0.1:11500 · nada sale de esta máquina",
    },
}

_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ARA 1150 · Elder Companion</title>
<style>
  *{box-sizing:border-box}
  body{margin:0;font-family:Georgia,"Iowan Old Style",serif;font-size:19px;line-height:1.55;color:#fdf6e9;
    background:radial-gradient(900px 520px at 88% -10%,#f5b04c33,transparent),radial-gradient(760px 480px at -10% 30%,#2f5d3a66,transparent),#14231a;min-height:100vh}
  .wrap{max-width:1120px;margin:0 auto;padding:26px 18px 50px}
  header{display:flex;flex-wrap:wrap;gap:16px;justify-content:space-between;align-items:flex-start}
  .badge{display:inline-block;padding:5px 13px;border:1px solid #f5b04c77;border-radius:999px;color:#f5b04c;font-size:13px;letter-spacing:.14em;font-family:system-ui,sans-serif}
  h1{margin:10px 0 6px;font-size:clamp(34px,5.4vw,54px);line-height:1.05}
  .sub{color:#cfdfc2;max-width:640px;margin:0;font-size:19px}
  .langs{display:flex;gap:6px;background:#ffffff10;border:1px solid #ffffff22;border-radius:999px;padding:5px;font-family:system-ui,sans-serif}
  .langs button{border:0;background:transparent;color:#e9f2e4;padding:10px 18px;border-radius:999px;cursor:pointer;font-weight:700;font-size:16px}
  .langs button.on{background:linear-gradient(120deg,#f5b04c,#e8833a);color:#2a1a05}
  .grid{display:grid;grid-template-columns:minmax(320px,7fr) minmax(300px,5fr);gap:18px;margin-top:24px}
  @media(max-width:880px){.grid{grid-template-columns:1fr}}
  .card{background:#ffffff0c;border:1px solid #ffffff20;border-radius:26px;padding:24px;backdrop-filter:blur(10px);box-shadow:0 18px 44px #00000055}
  h2{margin:0 0 16px;font-size:25px}
  .house{display:flex;flex-direction:column;align-items:center;margin:4px 0 10px}
  .roof{width:0;height:0;border-left:118px solid transparent;border-right:118px solid transparent;border-bottom:74px solid #bc6c25;position:relative}
  .chimney{position:absolute;right:-86px;top:6px;width:26px;height:52px;background:#8a4b16;border-radius:5px}
  .walls{width:196px;background:linear-gradient(#2f5d3a,#1d2b1f);border:2px solid #f5b04c55;border-top:0;border-radius:0 0 16px 16px;padding:18px 16px 20px;display:flex;justify-content:space-between;align-items:flex-end}
  .window{width:42px;height:42px;border-radius:10px;background:radial-gradient(circle at 50% 40%,#ffe3a3,#f5b04c);box-shadow:0 0 26px #f5b04caa}
  .door{width:44px;height:74px;border-radius:22px 22px 6px 6px;background:#7a4416;border:2px solid #f5b04c88}
  .next{background:linear-gradient(120deg,#f5b04c26,#e8833a1a);border:1px solid #f5b04c66;border-radius:20px;padding:18px 20px;margin:14px 0}
  .next .when{font-size:42px;font-weight:800;color:#f5b04c;line-height:1.1;font-family:system-ui,sans-serif}
  .item{display:flex;gap:14px;align-items:flex-start;padding:15px 16px;border:1px solid #ffffff1a;border-radius:18px;margin-bottom:11px;background:#ffffff08}
  .item .time{font-family:system-ui,sans-serif;font-weight:800;font-size:22px;color:#f5b04c;min-width:76px}
  .item .what{flex:1}.item .kind{font-size:14px;color:#b7c9ae;font-family:system-ui,sans-serif}
  .item.done{opacity:.55}.item.done .what{text-decoration:line-through}
  .item label{display:flex;gap:8px;align-items:center;font-size:16px;cursor:pointer;font-family:system-ui,sans-serif}
  .item input[type=checkbox]{width:26px;height:26px;accent-color:#f5b04c}
  label.f{display:block;font-size:16px;color:#cfdfc2;margin:14px 0 6px;font-family:system-ui,sans-serif}
  input[type=time],input[type=text],select{width:100%;padding:13px 15px;border-radius:14px;border:1px solid #ffffff2c;background:#0e1a12;color:#fdf6e9;font-size:19px}
  .btn{border:0;border-radius:999px;padding:15px 26px;font-weight:800;cursor:pointer;font-size:18px;font-family:system-ui,sans-serif;margin-top:18px}
  .btn.main{background:linear-gradient(120deg,#f5b04c,#e8833a);color:#2a1a05}
  .btn.ghost{background:#ffffff12;color:#fdf6e9;border:1px solid #ffffff2c}
  .chips{display:flex;flex-wrap:wrap;gap:8px}
  .chip{padding:7px 13px;border-radius:999px;background:#7fb06922;border:1px solid #7fb06955;font-size:15px;font-family:system-ui,sans-serif}
  .chip b{color:#f5b04c}
  ul.sug{margin:6px 0 0;padding-left:22px;color:#e9f2e4}
  .muted{color:#b7c9ae;font-size:16px}
  footer{margin-top:24px;color:#8fae94;font-size:16px;line-height:1.65}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div>
      <span class="badge">ARA 1150 · 11XX</span>
      <h1 data-i18n="title"></h1>
      <p class="sub" data-i18n="subtitle"></p>
    </div>
    <nav class="langs" aria-label="Language">
      <button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button>
    </nav>
  </header>

  <div class="grid">
    <section class="card">
      <div class="house" aria-hidden="true">
        <div class="roof"><div class="chimney"></div></div>
        <div class="walls"><div class="window"></div><div class="door"></div><div class="window"></div></div>
      </div>
      <p class="muted" id="who" style="text-align:center"></p>
      <div class="next">
        <div class="muted" data-i18n="nextUp"></div>
        <div class="when" id="next-when">–</div>
        <div id="next-what"></div>
      </div>
      <h2 data-i18n="today"></h2>
      <div id="timeline"></div>
    </section>

    <div>
      <section class="card">
        <h2 data-i18n="coverage"></h2>
        <div class="chips" id="coverage"></div>
        <h2 style="margin-top:22px" data-i18n="suggestions"></h2>
        <ul class="sug" id="suggestions"></ul>
        <button class="btn ghost" id="demo" data-i18n="loadDemo"></button>
      </section>
      <section class="card" style="margin-top:18px">
        <h2 data-i18n="addReminder"></h2>
        <label class="f" data-i18n="time"></label>
        <input type="time" id="f-time" value="10:00">
        <label class="f" data-i18n="reminderTitle"></label>
        <input type="text" id="f-title">
        <label class="f" data-i18n="category"></label>
        <select id="f-cat"></select>
        <button class="btn main" id="add" data-i18n="add"></button>
        <p class="muted" data-i18n="genericNote"></p>
        <p class="muted" id="msg"></p>
      </section>
    </div>
  </div>

  <footer><p data-i18n="limits"></p><p data-i18n="localNote"></p></footer>
</div>
<script id="i18n-data" type="application/json">__I18N__</script>
<script>
var I18N = JSON.parse(document.getElementById("i18n-data").textContent);
var CATS = ["wake","meal","hygiene","activity","social","rest","appointment","medication_reminder","other"];
var lang = localStorage.getItem("ara1150-lang") || "en";
if (!I18N[lang]) lang = "en";
var current = null;
var doneSet = {};
try { doneSet = JSON.parse(localStorage.getItem("ara1150-done") || "{}"); } catch (e) { doneSet = {}; }
function t(k){ return I18N[lang][k] || k; }
function esc(s){ return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;"); }
function applyLang(){
  document.documentElement.lang = lang === "pt" ? "pt-BR" : lang;
  document.title = "ARA 1150 · " + t("title");
  document.querySelectorAll("[data-i18n]").forEach(function(el){ el.textContent = t(el.getAttribute("data-i18n")); });
  document.querySelectorAll("[data-lang]").forEach(function(b){ b.classList.toggle("on", b.getAttribute("data-lang") === lang); });
  document.getElementById("f-title").placeholder = t("placeholderTitle");
  document.getElementById("f-cat").innerHTML = CATS.map(function(c){
    return '<option value="' + c + '">' + esc(t("cat_" + c)) + "</option>";
  }).join("");
  if (current) render(current);
}
document.querySelectorAll("[data-lang]").forEach(function(b){
  b.addEventListener("click", function(){
    lang = b.getAttribute("data-lang");
    localStorage.setItem("ara1150-lang", lang);
    applyLang();
  });
});
function render(data){
  current = data;
  document.getElementById("who").textContent =
    data.name + " · " + t("awake") + " " + data.wake + "–" + data.sleep +
    " · " + data.items_today + " " + t("itemsToday");
  if (data.next && data.next.length) {
    document.getElementById("next-when").textContent = data.next[0].time;
    document.getElementById("next-what").textContent =
      data.next[0].title + " (" + t("inMinutes").replace("{n}", data.next[0].in_minutes) + ")";
  } else {
    document.getElementById("next-when").textContent = "✓";
    document.getElementById("next-what").textContent = t("noNext");
  }
  document.getElementById("timeline").innerHTML = data.timeline.map(function(it, i){
    var key = it.time + "|" + it.title;
    var done = !!doneSet[key];
    return '<div class="item' + (done ? " done" : "") + '"><div class="time">' + esc(it.time) +
      '</div><div class="what">' + esc(it.title) + '<div class="kind">' + esc(t("cat_" + it.category)) +
      '</div></div><label><input type="checkbox" data-done="' + i + '"' + (done ? " checked" : "") +
      "> " + esc(t("done")) + "</label></div>";
  }).join("");
  document.querySelectorAll("[data-done]").forEach(function(box){
    box.addEventListener("change", function(){
      var it = current.timeline[Number(box.getAttribute("data-done"))];
      doneSet[it.time + "|" + it.title] = box.checked;
      localStorage.setItem("ara1150-done", JSON.stringify(doneSet));
      render(current);
    });
  });
  document.getElementById("coverage").innerHTML = CATS.filter(function(c){
    return data.coverage[c] > 0;
  }).map(function(c){
    return '<span class="chip">' + esc(t("cat_" + c)) + " <b>" + data.coverage[c] + "</b></span>";
  }).join("");
  document.getElementById("suggestions").innerHTML = (data.suggestions || []).map(function(s){
    return "<li>" + esc(t("sug_" + s)) + "</li>";
  }).join("") || "<li>—</li>";
}
document.getElementById("add").addEventListener("click", function(){
  var time = document.getElementById("f-time").value;
  var title = document.getElementById("f-title").value.trim();
  if (!time || !title || !current) return;
  current.timeline.push({ time: time, title: title,
    category: document.getElementById("f-cat").value, note: "", done_by_now: false });
  current.timeline.sort(function(a, b){ return a.time < b.time ? -1 : 1; });
  current.items_today = current.timeline.length;
  document.getElementById("f-title").value = "";
  render(current);
});
function loadDemo(){
  fetch("/api/demo").then(function(r){ return r.json(); }).then(render)
    .catch(function(e){ document.getElementById("msg").textContent = t("error") + e.message; });
}
document.getElementById("demo").addEventListener("click", loadDemo);
applyLang();
loadDemo();
</script>
</body>
</html>
"""

PAGE = _TEMPLATE.replace("__I18N__", json.dumps(I18N, ensure_ascii=False))
