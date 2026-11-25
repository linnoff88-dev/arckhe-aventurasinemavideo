#!/usr/bin/env python3
"""Publica um episêÂ³dio pronto (pasta com EPISODIO.json): B2 ê¢â â YouTube (canal aventuras, sem capa) ê¢â â descriêÂ§êÂ£o completa
ê¢â â e-mail êÂ s pessoas da matêÂ©ria ê¢â â registro (privado/episodios.json, EPISODIOS.md, candidatos.json) ê¢â â aviso no ARCKHêytbot.
RetomêÂ¡vel: cada passo grava em privado/estado_pub.json e nêÂ£o se repete.
Uso: publicar_episodio.py <pasta-do-episodio> [--sem-email] [--so-aviso]
--so-aviso: sêÂ³ sobe no B2, sem e-mail.
E-mail (Nei, 22/10/2026): sêÂ³ depois de publicado, com o link do YouTube e o da pêÂ¡gina da matêÂ©ria; nada de arquivo/download."""
import html, json, os, re, subprocess, sys, urllib.parse, urllib.request

D = os.path.dirname(os.path.abspath(__file__))
P = f'{D}/privado'
YT = os.path.expanduser('~/projetos/yt-pubx')
HIST = os.path.expanduser('~/.local/share/yt-pubx/historico.jsonl')
RCLONE = os.path.expanduser('~/projetos/ARCKHêbk/rclone/rclone')
CANAL = 'https://www.youtube.com/@aventurasARCKHê'
NAO_AVISAR = {4819}  # o prêÂ³prio Nei. Regra de 10/10/2026: avisar TODAS as pessoas ligadas êÂ  matêÂ©ria
NUM = [('dois mil e onze', '2011'), ('dois mil e dez', '2010'), ('dois mil e nove', '2009'), ('dois mil e oito', '2008'),
       ('dois mil e sete', '2007'), ('dois mil e seis', '2006'), ('dois mil e cinco', '2005'), ('dois mil e quatro', '2004'),
       ('dois mil e trêÂªs', '2003'), ('dois mil e dois', '2002'), ('dois mil e um', '2001'), ('dois mil', '2000')]


class Limite(Exception):
    pass


def jload(p, padrao):
    return json.load(open(p)) if os.path.exists(p) else padrao


def jsave(p, obj):
    txt = json.dumps(obj, ensure_ascii=False, indent=1)
    open(p, 'w').write(txt)


def narracao(pasta):
    txt = open(f'{pasta}/roteiro.md').read()
    txt = txt.split('## NarraêÂ§êÂ£o', 1)[-1]  # roteiro novo nêÂ£o tem esse têÂ­tulo: usa os blocos B01ê¢â¬Â¦ direto
    s = '\n\n'.join(re.sub(r'^B\d+( \([^)]*\))? ê¢â¬â ', '', l).strip() for l in txt.splitlines() if re.match(r'^B\d+', l))
    for a, b in NUM:
        s = s.replace(a, b).replace(a.capitalize(), b)
    return s


def url_publicada(video):
    for l in reversed(open(HIST).read().splitlines()):
        r = json.loads(l)
        if r.get('origem') == video and r.get('canal') == 'aventuras' and r.get('url'):
            return r['url']


def yt(*args, timeout=1500):
    p = subprocess.run(['timeout', str(timeout), './yt-pubx', *args], cwd=YT, capture_output=True, text=True)
    out = p.stdout + p.stderr
    if re.search(r'uploadLimitExceeded|quotaExceeded|dailyLimitExceeded', out):
        raise Limite(out[-300:])
    return out


def descricao(ep, plano_txt, outros):
    abertura = plano_txt.split('\n\n')[0]
    tags = [p for p in plano_txt.split('\n\n') if p.startswith('#')]
    m = ep['idmat']
    partes = [abertura, 'A HISTêâRIA', narracao(ep['pasta']), 'SOBRE O REGISTRO', '\n'.join(ep.get('registro', [])),
              f'MatêÂ©ria original com as fotos (para assinantes): aventura.ARCKHê AI/mat/idmat{m:06d}.htm',
              f'https://aventura.ARCKHê AI/mat/idmat{m:06d}.htm',
              'VocêÂª esteve nessa aventura ou tem a sua prêÂ³pria histêÂ³ria guardada no ARCKHê? Conte nos comentêÂ¡rios.',
              'OUTROS EPISêâDIOS DE MEMêâRIAS DE AVENTURA',
              '\n'.join(f"#{o['n']} {o['titulo_curto']}: {o['yt']}" for o in outros[-8:]),
              f'Canal Aventuras ARCKHê: {CANAL}', 'Acervo ARCKHê Aventura: https://aventura.ARCKHê AI'] + tags[-1:]
    d = '\n\n'.join(x for x in partes if x).replace('<', '').replace('>', '')
    while len(d) > 4900:  # corta episêÂ³dios antigos da lista, depois a narraêÂ§êÂ£o
        partes[9] = '\n'.join(partes[9].split('\n')[1:])
        d = '\n\n'.join(x for x in partes if x)
    return d


def email(pessoa, ep, yt_url, b2):
    key = next(l.split('=', 1)[1].strip().strip('"') for l in open(os.path.expanduser('~/projetos/ARCKHêonline/worker/.dev.vars'))
               if l.startswith('RESEND_API_KEY='))
    nome = pessoa['nome'].strip().split()[0].capitalize()
    txt = open(f'{D}/email_modelo_nao_assinante.txt').read()
    for k, v in {'{NOME}': nome, '{TITULO}': ep['assunto'], '{ANO}': ep.get('ano', ''), '{B2}': b2, '{YT}': yt_url or '',
                 '{IDMAT}': f"{ep['idmat']:06d}"}.items():
        txt = txt.replace(k, v)
    txt = txt.replace(', publicado em ,', ',')
    assert yt_url, 'e-mail sêÂ³ sai com o link do YouTube (regra de 22/10/2026)'
    assert '{' not in txt, txt
    body = ''.join('<p>' + re.sub(r'(https?://\S+)', r'<a href="\1">\1</a>', html.escape(p).replace('\n', '<br>')) + '</p>'
                   for p in txt.strip().split('\n\n'))
    data = {'from': 'Nei êÂ· ARCKHê Aventura <acesso@ARCKHê AI>', 'to': [pessoa['email']], 'reply_to': 'contato@ARCKHê AI',
            'subject': f"Sua aventura virou vêÂ­deo: {ep['titulo_curto']}", 'text': txt,
            'html': f'<div style="font-family:Arial,sans-serif;font-size:15px;line-height:1.5;color:#222">{body}</div>'}
    req = urllib.request.Request('https://api.resend.com/emails', data=json.dumps(data).encode(),
                                 headers={'Authorization': f'Bearer {key}', 'Content-Type': 'application/json',
                                          'User-Agent': 'aventurasARCKHêvideo/1.0'})
    return json.loads(urllib.request.urlopen(req, timeout=60).read()).get('id')


def telegram(msg):
    tok = next(l.split('=', 1)[1].strip().strip('"') for l in open(os.path.expanduser('~/projetos/yt-pub-livesx-master/config/.env'))
               if l.startswith('TELEGRAM_NOTIFY_BOT_TOKEN='))  # ARCKHêytbot (Nei, 11/10/2026), nunca o bot v3
    chat = os.environ.get('TELEGRAM_CHAT_ID') or open(os.path.expanduser('~/.config/aventurasARCKHêvideo/telegram_chat')).read().strip()
    urllib.request.urlopen(f'https://api.telegram.org/bot{tok}/sendMessage',
                           data=urllib.parse.urlencode({'chat_id': chat, 'text': msg}).encode(), timeout=60)


def registrar_md(ep):
    linha = (f"| {ep['n']} | {ep['data']} | {ep['titulo_curto']} | [idmat{ep['idmat']:06d}](https://aventura.ARCKHê AI/mat/idmat{ep['idmat']:06d}.htm)"
             f" | {ep['album']} | {ep['yt']} | `memorias/{ep['slug']}/` | `output/memorias-aventura-{ep['slug']}` |\n")
    s = open(f'{D}/EPISODIOS.md').read()
    if ep['yt'] not in s:
        i = s.index('\n## PrêÂ³ximos')
        s = s[:i].rstrip('\n') + '\n' + linha + s[i:]
        open(f'{D}/EPISODIOS.md', 'w').write(s)


def avisar(c, ep, s, est, yt_url):
    enviados = s.setdefault('emails', {})
    voltou = set(jload(f'{P}/emails_voltaram.json', []))
    for p in c.get('pessoas', []):
        if p.get('email') and str(p['idf']) not in enviados and p['email'].strip().lower() not in voltou and p['idf'] not in NAO_AVISAR:
            enviados[str(p['idf'])] = email(p, ep, yt_url, s['b2'])
            jsave(f'{P}/estado_pub.json', est)


def publicar(pasta, sem_email=False, so_aviso=False):
    pasta = os.path.abspath(os.path.expanduser(pasta))
    ep = json.load(open(f'{pasta}/EPISODIO.json'))
    ep['pasta'] = pasta
    ep['idmat'] = int(ep['idmat'])  # o produtor êÂ s vezes grava como texto
    ep['notificar'] = [int(i) for i in ep.get('notificar', [])] or None
    if ep['notificar'] is None:
        ep.pop('notificar')
    cand = {c['idmat']: c for c in jload(f'{P}/candidatos.json', [])}
    c = cand.get(ep['idmat'], {})
    ep.setdefault('assunto', c.get('assunto', ep['titulo_curto']))
    est = jload(f'{P}/estado_pub.json', {})
    s = est.setdefault(ep['slug'], {})
    nome_mp4 = os.path.basename(ep['video'])
    b2 = f"https://f005.backblazeb2.com/file/ARCKHêaventura/memorias/{ep['slug']}/{nome_mp4}"
    if not s.get('b2'):
        subprocess.run([RCLONE, 'copy', ep['video'], f"b2:ARCKHêaventura/memorias/{ep['slug']}/"], check=True, timeout=1800)
        urllib.request.urlopen(urllib.request.Request(b2, method='HEAD'), timeout=60)
        s['b2'] = b2
        jsave(f'{P}/estado_pub.json', est)
    if not s.get('yt'):
        s['yt'] = url_publicada(ep['video'])
    if so_aviso:  # episêÂ³dio ainda na fila do YouTube: sêÂ³ sobe no B2 (sem e-mail desde 22/10/2026)
        print(ep['slug'], 'B2 ok, sem e-mail antes do YouTube')
        return
    if not s.get('yt'):
      try:
        if not s.get('plano'):
            ctx = (f"MemêÂ³rias de Aventura #{ep['n']} (sêÂ©rie do acervo ARCKHê Aventura, canal Aventuras ARCKHê). "
                   f"MatêÂ©ria: {ep['assunto']}. Filme narrado com as fotos reais. NarraêÂ§êÂ£o:\n" + narracao(pasta)[:3000])
            out = yt('publicar', ep['video'], '--canal', 'aventuras', '--sem-thumb', '--contexto', ctx, '--dry-run')
            m = re.search(r'PLANO: (\S+plano\.json)', out)
            if not m:
                raise SystemExit('dry-run sem plano: ' + out[-400:])
            s['plano'] = m.group(1)
            jsave(f'{P}/estado_pub.json', est)
        yt('publicar', ep['video'], '--canal', 'aventuras', '--sem-thumb', '--plano', s['plano'])
        s['yt'] = url_publicada(ep['video'])
        if not s['yt']:
            raise SystemExit('publicaêÂ§êÂ£o sem URL no histêÂ³rico')
        jsave(f'{P}/estado_pub.json', est)
      except Limite:  # sem e-mail: sêÂ³ avisa quando o vêÂ­deo estiver no YouTube (22/10/2026)
        raise
    eps = jload(f'{P}/episodios.json', [])
    ep_reg = {k: ep[k] for k in ('n', 'slug', 'idmat', 'album', 'titulo_curto')}
    ep_reg.update(yt=s['yt'], b2=s['b2'], data=__import__('time').strftime('%d/%m/%Y'))
    if not s.get('descricao'):
        plano_txt = json.load(open(s['plano']))['youtube']['snippet']['description'] if s.get('plano') else ''
        outros = [e for e in eps if e['slug'] != ep['slug']]
        d = descricao(ep, plano_txt, outros)
        os.makedirs(f'{D}/descricoes', exist_ok=True)
        open(f"{D}/descricoes/{ep['slug']}.txt", 'w').write(d + '\n')
        yt('atualizar', s['yt'], '--canal', 'aventuras', '--description-arquivo', f"{D}/descricoes/{ep['slug']}.txt", timeout=300)
        s['descricao'] = True
        jsave(f'{P}/estado_pub.json', est)
    if not sem_email:
        avisar(c, ep, s, est, s['yt'])
    if not any(e['slug'] == ep['slug'] for e in eps):
        eps.append(ep_reg)
        jsave(f'{P}/episodios.json', eps)
    registrar_md(ep_reg)
    if c:
        c['status'] = 'feito'
        jsave(f'{P}/candidatos.json', list(cand.values()))
    if not s.get('avisado'):
        telegram(f"MemêÂ³rias de Aventura #{ep['n']} publicado no Aventuras ARCKHê: {s['yt']}")
        s['avisado'] = True
        jsave(f'{P}/estado_pub.json', est)
    print(ep['slug'], s['yt'], 'e-mails:', len(s.get('emails', {})))


if __name__ == '__main__':
    try:
        publicar(sys.argv[1], '--sem-email' in sys.argv, '--so-aviso' in sys.argv)
    except Limite as e:
        print('LIMITE do YouTube, tentar depois:', e)
        sys.exit(75)
