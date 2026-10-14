/** Datas editoriais sem horário devem manter o dia informado no Markdown. */
export function formatPostDate(
  date: Date,
  month: 'short' | 'long' = 'long',
): string {
  return date.toLocaleDateString('pt-BR', {
    day: '2-digit',
    month,
    year: 'numeric',
    timeZone: 'UTC',
  });
}
