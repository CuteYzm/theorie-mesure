"""Evidence-based, bilingual revision route for TD7–TD10 and the work mock."""
import hashlib
import html
import json
import re
import subprocess
from pathlib import Path

TD_FILES = {
    '06': 'TD06_FR_variables-aleatoires-reelles.pdf',
    '07': 'TD07_FR_vecteurs-aleatoires_corrige.pdf',
    '08': 'TD08_FR_conditionnement-et-regression_correction.pdf',
    '09': 'TD09_FR_fonctions-caracteristiques-et-vecteurs-gaussiens_correction.pdf',
    '10': 'TD10_FR_convergences-LGN-TCL_corrige.pdf',
}
MOCK_FILE = 'DS_Blanc_Proba_4A_Selection_5_FR.pdf'
LEVELS = {'core': ('优先会用', 'Prioritaire'), 'next': ('二轮补充', 'Deuxième passage'), 'defer': ('本轮暂缓', 'Différer')}
PROOF_LEVELS = {'core': ('先背这份证明', 'Preuve prioritaire'), 'next': ('有余力再补证明', 'Preuve au second passage'), 'defer': ('完整证明暂缓', 'Preuve à différer')}
DIFFICULTIES = {'A': ('A · 基础短证', 'A · Élémentaire'), 'B': ('B · 中档证明', 'B · Intermédiaire'), 'C': ('C · 高难，本轮放弃', 'C · Difficile, exclu ici')}


def esc(value):
    return html.escape(str(value), quote=True)


def bi(zh, fr):
    return f'<span class="lang-zh">{esc(zh)}</span><span class="lang-fr" lang="fr">{esc(fr)}</span>'


def columns(zh, fr):
    return f'<div class="final-columns"><div class="final-prose final-zh" lang="zh-CN"><div class="final-language">中文</div>{zh}</div><div class="final-prose final-fr" lang="fr"><div class="final-language">Français</div>{fr}</div></div>'


def anchor(kind, key):
    return '#final-' + kind + '-' + key.replace('.', '-')


def result_links(keys, kind='statements'):
    return ' '.join(f'<a href="{anchor(kind, key)}">{esc(key)}</a>' for key in keys)


def load(base):
    data = json.loads((base / 'content/final-sprint.json').read_text(encoding='utf-8'))
    evidence = json.loads((base / 'td-evidence.json').read_text(encoding='utf-8'))
    for source in evidence['sources'].values():
        path = base.parent / source['path']
        if not path.is_file():
            path = base.parent / 'origin' / source['path']
        if hashlib.sha256(path.read_bytes()).hexdigest() != source['sha256']:
            raise ValueError('TD source changed: refresh analysis for ' + source['path'])
    return data, evidence


def reference(ref, evidence, suffix=''):
    td, exercise = ref.split(':')
    source = evidence['sources'][td]
    item = evidence['exercises'][td][exercise]
    url = '../origin/' + source['path'] + '#page=' + str(item['page'])
    return f'<a href="{esc(url)}" target="_blank" rel="noopener">TD{int(td)} {exercise}{esc(suffix)} · p. {item["page"]}</a>'


def priorities(data, scope, rappel_data=None):
    labels = {}
    if rappel_data:
        from shortest_path import relevance
        required = relevance(rappel_data)
    else:
        required = {}
    assessments = {item['key']:item for item in data['proof_assessment']}
    proof_keys = {entry['key'] for chapter in scope['proofs']['chapters'] for entry in chapter['entries']}
    if set(assessments) != proof_keys:
        raise ValueError('Every required proof must have an independent difficulty assessment')
    for kind, group in scope.items():
        for chapter in group['chapters']:
            for entry in chapter['entries']:
                key = entry['key']
                related = [m for m in data['methods'] if key in m['results']]
                tier = 'core' if related else 'next'
                zh = '用于：' + '、'.join(m['zh_title'] for m in related) if related else '本轮基础路线未直接展开；先完成八类方法，再按原清单补充。'
                fr = 'Utile pour : ' + ' ; '.join(m['fr_title'] for m in related) if related else 'Non développé directement dans ce parcours ; compléter après les huit méthodes.'
                low = [d for d in data['deferred'] if key in d['results']]
                if low:
                    tier, zh, fr = 'defer', low[0]['reason'], low[0]['reason_fr']
                if key in ['9.89', '9.103', '10.33', '10.35', '10.37', '13.27', '13.27-extra', '13.53']:
                    tier = 'next'
                    zh = '会用结论即可，放在本轮主线之后；不优先背完整推导。'
                    fr = 'Savoir appliquer le résultat après le parcours principal ; ne pas commencer par sa démonstration.'
                if key in ['12.33', '12.39']:
                    tier = 'next'
                    zh = '了解退化与非退化之别；本轮先会线性变换与协方差判独立，构造和一般密度推导暂缓。'
                    fr = 'Distinguer les cas dégénéré et non dégénéré ; privilégier images linéaires et covariance, différer construction et densité générale.'
                if kind == 'proofs':
                    assessment = assessments[key]
                    tier, zh, fr = assessment['tier'], assessment['reason'], assessment['reason_fr']
                    labels[(kind,key)] = (tier,zh,fr,assessment)
                else:
                    if key in required:
                        locations = ' ; '.join(f'Rappel{int(td)} p.'+','.join(map(str,pages)) for td,pages in required[key])
                        tier,zh,fr = 'core',locations+'：陈述和基本用法必会，完整证明按难度另列。',locations+' : énoncé et application exigés ; preuve complète classée séparément.'
                    labels[(kind, key)] = (tier, zh, fr)
    return labels


def badge(kind, label):
    tier, zh, fr = label[:3]
    names = PROOF_LEVELS if kind == 'proofs' else LEVELS
    extra = ''
    if kind == 'proofs':
        assessment = label[3]
        extra = f'<div class="proof-difficulty difficulty-{assessment["difficulty"]}"><strong>{bi(*DIFFICULTIES[assessment["difficulty"]])}</strong><span>{bi(assessment["tools"],assessment["tools_fr"])}</span></div>'
    return extra + f'<div class="revision-marker priority-{tier}"><strong class="priority-badge">{bi(*names[tier])}</strong><span>{bi(zh,fr)}</span></div>'


def assessment_table(data, evidence, scope):
    entries = {entry['key']:entry for chapter in scope['proofs']['chapters'] for entry in chapter['entries']}
    counts = {level:sum(x['difficulty']==level for x in data['proof_assessment']) for level in DIFFICULTIES}
    rows = []
    for item in sorted(data['proof_assessment'],key=lambda x:(x['difficulty'],{'core':0,'next':1,'defer':2}[x['tier']])):
        key, level = item['key'],item['difficulty']
        title = entries[key]
        refs = ' '.join(reference(ref,evidence) for ref in item['refs'])
        rows.append(f'<tr class="assessment-{level}"><th><a href="{anchor("proofs",key)}">{esc(key)}</a><div>{bi(title["zh_title"],title["title"])}</div><strong class="difficulty-label">{bi(*DIFFICULTIES[level])}</strong></th><td>{bi(item["tools"],item["tools_fr"])}</td><td><p>{bi(item["reason"],item["reason_fr"])}</p><p>{bi(item["evidence"],item["evidence_fr"])}</p><div class="sprint-refs">{refs}</div></td><td>{bi(*PROOF_LEVELS[item["tier"]])}</td></tr>')
    return f'''<details class="proof-assessment" id="sprint-proof-difficulty" open><summary>{bi(f'先看全部证明的难度：A {counts["A"]} 份 · B {counts["B"]} 份 · C {counts["C"]} 份',f'Difficulté de toutes les preuves : A {counts["A"]} · B {counts["B"]} · C {counts["C"]}')}</summary>
<div class="assessment-intro"><p>{bi('分档依据是当前证明稿需要的前置工具、推理链和易漏条件，不按篇幅、公式长短或是否出现在模拟卷分档。A：一个基本机制即可；B：近似链、双向唯一性、两次极限或多个标准工具配合；C：一般矩阵构造与多维换元等跨工具推导。','Le classement porte sur les prérequis, la chaîne logique et les conditions délicates du texte actuel, pas sur sa longueur ni sur sa présence dans le sujet blanc. A : un mécanisme élémentaire. B : approximation, unicité dans les deux sens, doubles limites ou plusieurs outils standards. C : construction matricielle générale et changement multidimensionnel combinés.')}</p>
<p>{bi('这是可核查的相对分档，不是老师的官方难度评级。默认前置的 Tonelli、Fatou、π–λ 唯一性、Lévy 可以直接引用；若这些工具尚不会用，相应 B 档的实际负担会更高。21 份按原证明块计数，13.9 内部第一引理是 A、第二引理是 B。','Ce classement relatif et explicite n’est pas une notation officielle. Tonelli, Fatou, l’unicité par π–λ et Lévy sont utilisables comme prérequis ; sans eux, certaines preuves B coûtent davantage. Les 21 blocs suivent le document : dans 13.9, le premier lemme est A et le second B.')}</p>
<p>{bi('结论：现有证明稿只有 12.39 明显进入 C 档，默认放弃其完整证明。9.76 是 A 档，但复现低，也可暂缓；13.53 是 B 档的短应用，不能因为带“向量”就误标为高难。实用性另列，不把“结论常用”误写成“整份证明频繁被要求”。','Conclusion : seule 12.39 entre clairement en C dans ce texte, et sa preuve complète est exclue par défaut. 9.76 est A mais peu récurrente, donc différable. 13.53 est une application B, pas difficile par le seul mot « vectoriel ». L’utilité est évaluée séparément de la fréquence des demandes de preuve complète.')}</p></div>
<div class="sprint-table-wrap"><table class="sprint-table proof-assessment-table"><thead><tr><th>{bi('证明与难度','Preuve et difficulté')}</th><th>{bi('分档依据','Motif du niveau')}</th><th>{bi('实用性、基础重要性与 TD 依据','Utilité, rôle et références TD')}</th><th>{bi('本轮建议','Choix de révision')}</th></tr></thead><tbody>{''.join(rows)}</tbody></table></div></details>'''


def render(base, scope, rappel_data=None):
    data, evidence = load(base)
    if rappel_data:
        from shortest_path import relevance
        proof_refs=relevance(rappel_data,'proofs')
        for assessment in data['proof_assessment']:
            if assessment['key'] in proof_refs and assessment['difficulty']!='C':
                locations=' ; '.join(f'Rappel{int(td)} p.'+','.join(map(str,pages)) for td,pages in proof_refs[assessment['key']])
                assessment['tier']='core'
                assessment['reason']=locations+' 对应最短路径的同步证明；按 A/B 难度逐步复现。'
                assessment['reason_fr']=locations+' : preuve associée au parcours minimal, à reproduire progressivement selon A/B.'
        data['proof_core']=[x['key'] for x in data['proof_assessment'] if x['tier']=='core']
        data['proof_next']=[x['key'] for x in data['proof_assessment'] if x['tier']=='next']
    prose = {f'{kind}/{item.get("id",item.get("n"))}/{lang}': item[lang]
             for kind in ['methods','mock'] for item in data[kind] for lang in ['zh','fr']}
    from final_summary import typeset_prose
    compiled = typeset_prose(base, prose)
    def body(kind, item):
        key = f'{kind}/{item.get("id",item.get("n"))}'
        return columns(compiled[key+'/zh'], compiled[key+'/fr'])
    introduction = f'<div class="sprint-notice">{columns("<p>"+esc(data["scope"]["zh"])+"</p>","<p>"+esc(data["scope"]["fr"])+"</p>")}<p>{bi(data["scope"]["reviewed"],data["scope"]["reviewed_fr"])}</p></div>'
    easy_core = [x['key'] for x in data['proof_assessment'] if x['difficulty']=='A' and x['tier']=='core']
    medium_core = [x['key'] for x in data['proof_assessment'] if x['difficulty']=='B' and x['tier']=='core']
    route = f'''<div class="sprint-route"><h3>{bi('先难度、后收益的复习顺序','Difficulté puis rendement de révision')}</h3><ol>
<li>{bi('先学 A 档中实用性高的短证，可按同一模板合并学习：','Commencer par les preuves A utiles, regroupées par mécanisme :')} {result_links(easy_core,'proofs')} {bi('另补 13.9 的第一引理（A），第二引理可随后。','Ajouter le premier lemme de 13.9 (A), puis éventuellement le second.')}</li>
<li>{bi('再处理 B 档的共用工具；按表中用途选，不要求一口气全部背完：','Passer aux outils B selon leur utilité dans le tableau, sans tout mémoriser d’un seul coup :')} {result_links(medium_core,'proofs')}</li>
<li>{bi('知识与计算按下面八类方法练，每类先做所列一题。模拟卷只核对 A–C，即 1–11 题；D / Kaoyan 明确不考。','Pour les connaissances et calculs, faire d’abord un exercice de chacune des huit méthodes. Le sujet blanc sert à vérifier A–C, questions 1–11 seulement ; D / Kaoyan est hors examen.')}</li>
</ol><p>{bi('默认只显示优先卡片。下方可切换二轮补充或全部条目；原有 90 条陈述和 21 份证明均保留。会用结论与会背证明是两项不同要求。','Seules les fiches prioritaires sont affichées par défaut. Le filtre permet les compléments ou la totalité des 90 résultats et 21 preuves. Savoir appliquer et savoir démontrer sont deux exigences distinctes.')}</p></div>'''
    recurring = []
    methods = []
    search = []
    for method in data['methods']:
        refs = ' '.join(reference(ref,evidence) for ref in method['refs'])
        recurring.append(f'<tr><th><a href="#sprint-{method["id"]}">{bi(method["zh_title"],method["fr_title"])}</a></th><td class="sprint-refs">{refs}</td><td>{", ".join(map(str,method["mock"]))}</td></tr>')
        identifier = 'sprint-' + method['id']
        opened = ' open' if method['id']=='density' else ''
        methods.append(f'''<details class="sprint-method" id="{identifier}"{opened}><summary>{bi(method['zh_title'],method['fr_title'])}</summary>{body('methods',method)}<div class="sprint-practice"><strong>{bi('先练一题','Premier exercice')}</strong> {reference(method['practice'],evidence,'(1–3)' if method['id']=='gaussian' else '')}<span>{bi('对应陈述','Résultats')} {result_links(method['results'])}</span></div></details>''')
        search.append({'id':identifier,'chapter':'final-summary','type':'exercise','title':method['zh_title'],'fr':method['fr_title'],'original_title':method['fr_title'],'text':method['zh_title']+' '+method['zh'],'fr_text':method['fr_title']+' '+method['fr']})
    table = f'''<h3>{bi('哪些方法反复出现','Méthodes récurrentes observées')}</h3><p>{bi('下表给出可核查的出现位置，不把重叠题型换算成押题概率。TD10 的 1.17–1.19 是前十题之外的基础补充，单独列明。','Le tableau donne des occurrences vérifiables, sans les convertir en probabilités d’examen. TD10 1.17–1.19 sont des compléments élémentaires au-delà des dix premiers.')}</p><div class="sprint-table-wrap"><table class="sprint-table"><thead><tr><th>{bi('方法','Méthode')}</th><th>{bi('TD 依据（点击到 PDF 页）','Références TD (pages PDF)')}</th><th>{bi('模拟卷题号','Sujet blanc')}</th></tr></thead><tbody>{''.join(recurring)}</tbody></table></div>'''
    proof_notes = f'''<div class="sprint-proof-guide"><h3>{bi('按方法合并学，减少逐条死背','Regrouper les mécanismes de preuve')}</h3><p>{bi('事件连续性：9.29(I–II)；指示函数与单调收敛：9.38、9.57；Fatou 加控制函数：9.70；独立性与方差展开：9.108(I–II)；矩形上的唯一性：10.16；特征函数直接代入与控制收敛：12.12、12.29；尾并集与独立乘积：13.9。','Continuité des événements : 9.29(I–II) ; indicatrices et convergence monotone : 9.38, 9.57 ; Fatou et domination : 9.70 ; indépendance et variance : 9.108(I–II) ; unicité sur rectangles : 10.16 ; substitution et domination pour les fonctions caractéristiques : 12.12, 12.29 ; unions de queues et produits indépendants : 13.9.')}</p><p><strong>{bi('用途较专门或完整证明优先级较低，第二轮','Preuves moins centrales ou spécialisées, second passage')}</strong>：{result_links(data['proof_next'],'proofs')}</p><p>{bi('π–λ 唯一性是 10.16 的前置工具，不能略掉反向论证；知道高斯向量 Lévy 定理即可完成 13.53，不要求把 Lévy 的长证明加进去。9.76 低难低复现暂缓；12.39 高难放弃。','L’unicité par π–λ reste nécessaire pour le retour de 10.16. Dans 13.53, utiliser Lévy vectoriel sans en ajouter la longue démonstration. Différer 9.76, facile mais peu récurrente ; abandonner la preuve difficile 12.39.')}</p></div>'''
    uncommon = []
    for item in data['deferred']:
        refs = ' '.join(reference(ref,evidence) for ref in item.get('refs',[]))
        uncommon.append(f'<li><strong>{bi(item["zh"],item["fr"])}</strong><p>{bi(item["reason"],item["reason_fr"])}</p><div class="sprint-refs">{refs}</div></li>')
    defer = f'<details class="sprint-defer"><summary>{bi("哪些暂缓：少见内容与偏难小问","À différer : sujets rares ici et sous-questions difficiles")}</summary><p>{bi("这里的“少见”仅限本次资料，不是所有考试中的普遍频率。前十题中的难小问也已经拆开；不要机械跳过整个题目。","La rareté concerne seulement ces documents, pas tous les examens. Les sous-questions difficiles des dix premiers ont été séparées ; ne pas abandonner mécaniquement tout un exercice.")}</p><ul>{"".join(uncommon)}</ul><p>{bi("TD 的第二、三部分只选普通基础补充。第四部分 Kaoyan 与模拟卷 D 部分已按明确考试范围排除，不布置、不计频次。","Dans les parties 2 et 3 des TD, seuls les compléments élémentaires ordinaires sont retenus. La quatrième partie Kaoyan et la partie D du sujet blanc sont exclues : aucun exercice ni comptage de récurrence.")}</p></details>'
    mock_url = '../origin/' + evidence['sources']['mock']['path']
    tendency = f'''<div class="sprint-exam"><h3>{bi('模拟卷仅看 A–C 的题型结构','Format du sujet blanc : A–C uniquement')}</h3><p>{bi('事实：A 有 3 道课程题，B 有 2 道证明题，C 有 6 道基础计算题；D / Kaoyan 不考，已排除。题面要求说明理由并写明假设。这里观察题型，不按 B 部分出现的具体题号指定必背证明。','Fait : A contient 3 questions de cours, B 2 démonstrations, C 6 calculs fondamentaux. D / Kaoyan est hors examen et exclu. La consigne demande justification et hypothèses. Ce format ne choisit pas les preuves à apprendre selon les seuls numéros de B.')}</p><p>{bi('推断：需要练习准确陈述、完整短证明和标准计算；条件期望、密度与独立性、混合律、线性高斯、收敛均值得训练。该文件标为工作版且无正式分值，不能据此预测各章分数或保证正式卷相同。','Déduction : entraîner énoncés précis, preuves courtes complètes et calculs standards ; conditionnement, densités et indépendance, mélanges, gaussiennes linéaires et convergences. Cette version de travail sans barème ne prédit ni les points par chapitre ni l’épreuve finale.')}</p><a href="{esc(mock_url)}" target="_blank" rel="noopener">{bi('打开模拟卷原文（D 已排除）','Ouvrir le sujet blanc (D exclue)')}</a></div>'''
    mock_cards = []
    for item in data['mock']:
        identifier = 'sprint-mock-' + str(item['n'])
        mock_cards.append(f'<details class="sprint-mock" id="{identifier}"><summary><span>{item["n"]}. {esc(item["title"])}</span></summary>{body("mock",item)}<p class="sprint-refs"><a href="{esc(mock_url)}#page={1 if item["n"]<=8 else 2}" target="_blank" rel="noopener">PDF · p. {1 if item["n"]<=8 else 2}</a><a href="#sprint-{item["topic"]}">{bi("回看方法","Revoir la méthode")}</a></p></details>')
        search.append({'id':identifier,'chapter':'final-summary','type':'exercise','title':f'模拟卷 {item["n"]} '+item['title'],'fr':item['title'],'original_title':item['title'],'text':item['title']+' '+item['zh'],'fr_text':item['title']+' '+item['fr']})
    sources = ' '.join(f'<a href="../origin/{esc(v["path"])}" target="_blank" rel="noopener">{esc(k if k=="mock" else "TD"+str(int(k)))} · {v["pages"]} p.</a>' for k,v in evidence['sources'].items())
    latest='<div class="path-previous-note"><p>'+bi('最新优先级请先看“最短复习路径”：以 Rappel 为必会主线。以下保留 TD 复现、证明难度和模拟卷备查；相关陈述与同步证明已按 Rappel 提升优先级。','Suivre d’abord le parcours minimal fondé sur les Rappels. Les occurrences TD, difficultés et le sujet blanc restent consultables ; les résultats et preuves associés ont été rehaussés.')+' <a href="#final-shortest">'+bi('进入最短复习路径','Ouvrir le parcours minimal')+'</a></p></div>' if rappel_data else ''
    markup = latest + introduction + assessment_table(data,evidence,scope) + route + table + ''.join(methods) + proof_notes + defer + tendency + f'<h3>{bi("模拟卷 A–C 自测：先做，再展开核对","Autoévaluation A–C : répondre avant de déplier")}</h3>' + ''.join(mock_cards) + f'<footer class="sprint-refs">{sources}</footer>'
    return markup, priorities(data,scope,rappel_data), search
