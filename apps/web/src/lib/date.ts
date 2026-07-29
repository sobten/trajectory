// Форматирование дат для интерфейса: ДД.ММ.ГГГГ (требование ТЗ).

/** Форматирует дату в вид ДД.ММ.ГГГГ (в локальном часовом поясе пользователя). */
export function formatDate(date: Date): string {
  const dd = String(date.getDate()).padStart(2, '0');
  const mm = String(date.getMonth() + 1).padStart(2, '0');
  const yyyy = date.getFullYear();
  return `${dd}.${mm}.${yyyy}`;
}

/**
 * Возвращает текущую ISO-неделю: { year, week }.
 * Неделя начинается с понедельника; 1-я неделя — та, что содержит 4 января.
 */
export function getCurrentIsoWeek(date: Date = new Date()): { year: number; week: number } {
  const d = new Date(Date.UTC(date.getFullYear(), date.getMonth(), date.getDate()));
  // Приводим к четвергу текущей недели — он всегда в «правильном» ISO-году.
  const dayNum = d.getUTCDay() || 7; // воскресенье = 7
  d.setUTCDate(d.getUTCDate() + 4 - dayNum);
  const yearStart = new Date(Date.UTC(d.getUTCFullYear(), 0, 1));
  const week = Math.ceil(((d.getTime() - yearStart.getTime()) / 86400000 + 1) / 7);
  return { year: d.getUTCFullYear(), week };
}
