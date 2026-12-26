// Diagnostico do 401: que TIPO de chave e, e o codigo do erro. Nunca imprime a chave nem o texto da resposta.
const K = (process.env.COMPOSIO_API_KEY || '').trim(), bruto = process.env.COMPOSIO_API_KEY || '';
const tipo = (K.match(/^(ak|ck|oak|uak|usr|comp)_/) || [])[1] || 'sem prefixo conhecido';
console.log('tipo:', tipo, '· espaco sobrando:', bruto !== K ? 'sim' : 'nao', '· vazia:', K ? 'nao' : 'sim');
const ve = async (nome, u, h) => { try { const r = await fetch(u, { headers: { [h]: K }, signal: AbortSignal.timeout(20000) }); const j = await r.json().catch(() => ({})); console.log(nome, r.status, '· codigo', Number(j.error?.code) || '', '· nome', String(j.error?.slug || '').replace(/[^A-Za-z_]/g, '').slice(0, 60)); } catch { console.log(nome, 'sem resposta'); } };
await ve('projeto', 'https://backend.composio.dev/api/v3/auth/session/info', 'x-api-key');
await ve('ligacoes', 'https://backend.composio.dev/api/v3/connected_accounts?limit=1', 'x-api-key');
