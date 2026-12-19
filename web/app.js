const tg = window.Telegram?.WebApp;
if (tg) { tg.ready(); tg.expand(); }
const content = document.getElementById("content");
const descriptions = {
  "Главная": "Выбери раздел меню. Новые функции появятся здесь позже.",
  "Профиль": "Здесь появится информация о твоём Telegram-профиле.",
  "Функции": "Здесь будут собраны инструменты и дополнительные возможности бота.",
  "Настройки": "Здесь можно будет настроить приложение под себя."
};
document.querySelectorAll(".menu-card").forEach(button => {
  button.addEventListener("click", () => {
    document.querySelectorAll(".menu-card").forEach(item => item.classList.remove("active"));
    button.classList.add("active");
    const page = button.dataset.page;
    content.innerHTML = '<span class="content-label">ТЕКУЩИЙ РАЗДЕЛ</span><h2></h2><p></p>';
    content.querySelector("h2").textContent = page;
    content.querySelector("p").textContent = descriptions[page];
    if (tg?.HapticFeedback) tg.HapticFeedback.impactOccurred("light");
  });
});
