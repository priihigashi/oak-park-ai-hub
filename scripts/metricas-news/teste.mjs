// Teste da chave: só leitura. Imprime apenas sim/nao e codigo de resposta (o registro deste repo e publico).
const K = (process.env.COMPOSIO_API_KEY || '').trim(), B = 'https://backend.composio.dev';
if (!K) { console.log('chave: vazia'); process.exit(1); }
const pede = async (u, o = {}) => { try { const r = await fetch(B + u, { ...o, headers: { 'x-api-key': K, 'content-type': 'application/json' }, signal: AbortSignal.timeout(40000) }); return [r.status, await r.json().catch(() => ({}))]; } catch { return [0, {}]; } };
const [s, j] = await pede('/api/v3/connected_accounts?toolkit_slugs=instagram&limit=50');
const itens = j.items || [];
console.log('lista de ligacoes: resposta', s, '· achou instagram:', itens.length > 0 ? 'sim' : 'nao');
const eNews = (x) => JSON.stringify([x.alias, x.word_id, x.id]).match(/tentandochegaratevoce|instagram_back-salute/);
const news = itens.find((x) => x.status === 'ACTIVE' && eNews(x));
console.log('ligacao do News: ', news ? 'sim' : 'nao', '· campos:', Object.keys(itens[0] || {}).join(','));
if (news) {
  const [p, d] = await pede('/api/v3.1/tools/execute/proxy', { method: 'POST', body: JSON.stringify({ connected_account_id: news.id, endpoint: 'https://graph.instagram.com/v23.0/me', method: 'GET', parameters: [{ name: 'fields', value: 'username', type: 'query' }] }) });
  console.log('leitura: resposta', p, d.status ?? '', '· conta certa:', d.data?.username === 'tentandochegaratevoce' ? 'sim' : 'nao');
}
