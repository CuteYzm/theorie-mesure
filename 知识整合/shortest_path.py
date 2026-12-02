"""Rappel-led minimal route, using the existing coded bilingual proof corpus."""
from pathlib import Path
import hashlib,json

from final_summary import typeset_prose


def load(base):
    data=json.loads((base/'content/shortest-path.json').read_text(encoding='utf-8'))
    for source in data['sources'].values():
        path=base.parent/source['path']
        if not path.is_file():
            path=base.parent/'origin'/source['path']
        if hashlib.sha256(path.read_bytes()).hexdigest()!=source['sha256']:
            raise ValueError('Rappel changed: review '+source['path'])
    for stage in data['stages']:
        covered=set(stage['context_pages'])
        covered.update(p for unit in stage['units'] for p in unit['pages'])
        expected=set(range(1,data['sources'][stage['td']]['pages']+1))
        if covered!=expected:
            raise ValueError('Incomplete Rappel slide mapping: '+stage['td'])
        assigned=[ref for unit in stage['units'] for ref in unit.get('exercises',[])]
        if len(assigned)!=len(set(assigned)) or set(assigned)!=set(stage['core']):
            raise ValueError('Exercise assignments must occur exactly once per stage')
        if len(data['triage'][stage['td']])!=10 or len(data['triage_fr'][stage['td']])!=10:
            raise ValueError('First ten exercise decisions missing')
    return data


def relevance(data,kind='results'):
    result={}
    for stage in data['stages']:
        for unit in stage['units']:
            for key in unit.get(kind,[]):
                result.setdefault(key,[]).append((stage['td'],unit['pages']))
    return result


def render(base,scope,evidence):
    from td_priority import bi,esc,columns,reference,anchor
    data=load(base)
    proofs={entry['key']:entry for chapter in scope['proofs']['chapters'] for entry in chapter['entries']}
    prose={}
    for stage in data['stages']:
        for unit in stage['units']:
            for lang in ['zh','fr']:
                prose[unit['id']+'/'+lang]=unit[lang]
                if unit.get('special'):
                    prose[unit['id']+'/special/'+lang]=unit['special'][lang]
    for ref,item in data['exercises'].items():
        for key in ['zh','fr','answer','answer_fr']:
            prose[ref+'/'+key]=item[key]
    markup=typeset_prose(base,prose)
    def source_link(td,page):
        source=data['sources'][td]
        return f'<a target="_blank" rel="noopener" href="../origin/{esc(source["path"])}#page={page}">Rappel{int(td)} · p. {page}</a>'
    def exercise(ref):
        item=data['exercises'][ref]
        identifier='path-ex-'+ref.replace(':','-').replace('.','-')
        question=columns(markup[ref+'/zh'],markup[ref+'/fr'])
        answer=columns(markup[ref+'/answer'],markup[ref+'/answer_fr'])
        return f'''<section class="path-exercise" id="{identifier}"><h5>{bi('现在做题','Exercice immédiat')} · {reference(ref,evidence)} <span>{esc(item['parts']) if item['parts']!='全题' else bi('全题','Entier')}</span></h5>{question}<details class="path-answer"><summary>{bi('先独立做，再展开核对','Répondre avant de déplier la correction')}</summary>{answer}</details></section>'''
    stages=[];search=[]
    proof_seen=set()
    for index,stage in enumerate(data['stages']):
        units=[]
        for unit in stage['units']:
            refs=' '.join(source_link(stage['td'],p) for p in unit['pages'])
            refs+=' '+' '.join(source_link(x['td'],x['page']) for x in unit.get('extra_sources',[]))
            special=''
            if unit.get('special'):
                sp=unit['special']
                special=f'<div class="rappel-case"><h5>{bi(sp["title"],sp["fr_title"])}</h5>{columns(markup[unit["id"]+"/special/zh"],markup[unit["id"]+"/special/fr"])}</div>'
            knowledge=f'<div class="final-columns"><div class="final-prose final-zh" lang="zh-CN"><div class="final-language">中文</div>{markup[unit["id"]+"/zh"]}</div><div class="final-prose final-fr" lang="fr"><div class="rappel-source"><h5>{esc(unit["fr_title"])}</h5><div class="rappel-source-body">{markup[unit["id"]+"/fr"]}</div></div></div></div>'
            proof_blocks=[]
            for key in unit['proofs']:
                if key=='12.39':
                    raise ValueError('C proof must not enter the minimal path')
                if key in proof_seen:
                    continue
                proof_seen.add(key)
                entry=proofs[key]
                title=f'{key} · {entry["zh_title"]}'
                fr='<div class="final-source-box final-source-proof"><h5 class="final-source-heading">'+esc(entry['title'])+'</h5><div class="final-source-statement">'+entry['fr']+'</div></div><div class="final-proof-steps">'+entry['fr_proof']+'</div>'
                body=columns('<h5>'+esc(entry['zh_title'])+'</h5>'+entry['zh'],fr)
                proof_blocks.append(f'<details class="path-proof" id="path-proof-{key.replace(".","-")}"><summary>{bi("同步练证明", "Preuve en parallèle")} · {bi(title,entry["title"])}</summary>{body}<p class="path-proof-source"><a href="{anchor("proofs",key)}">{bi("原证明卡片及 PDF 来源", "Fiche source et PDF")}</a></p></details>')
            units.append(f'''<section class="path-unit" id="{unit['id']}"><header><h4>{bi(unit['title'],unit['fr_title'])}</h4><p class="sprint-refs">{refs}</p></header>{knowledge}{special}{''.join(proof_blocks)}{''.join(exercise(ref) for ref in unit.get('exercises',[]))}<p class="path-checkpoint"><strong>{bi('过关再继续','Avant de continuer')}</strong> {bi(unit['check'],unit['check_fr'])}</p></section>''')
            search.append({'id':unit['id'],'chapter':'final-summary','type':'exercise','title':'最短路径 '+unit['title'],'fr':unit['fr_title'],'original_title':unit['fr_title'],'text':'最短路径 Rappel'+str(int(stage['td']))+' TD'+str(int(stage['td']))+' '+unit['title']+' '+unit['zh'],'fr_text':'Parcours minimal Rappel'+str(int(stage['td']))+' '+unit['fr_title']+' '+unit['fr']})
        rows=''.join(f'<tr><th>{reference(stage["td"]+":1."+str(n),evidence)}</th><td>{bi(stage["td"]+":1."+str(n)+" · "+data["triage"][stage["td"]][n-1],data["triage_fr"][stage["td"]][n-1])}</td></tr>' for n in range(1,11))
        exercise_choices=f'<details class="path-triage"><summary>{bi("前十题逐题取舍：同型巩固与跳过的小问", "Choix dans les dix premiers : renforts et exclusions")}</summary><div class="sprint-table-wrap"><table class="sprint-table"><tbody>{rows}</tbody></table></div></details>'
        checkpoints=''.join(f'<label><input type="checkbox" data-path-check="{stage["td"]}-{key}"><span>{bi(zh,fr)}</span></label>' for key,zh,fr in [('knowledge','Rappel 知识能独立说出','Notions du rappel restituées'),('proof','本讲证明能复现／定义验证会写','Preuves ou vérifications reproduites'),('exercise','本讲核心题能独立做','Exercices essentiels résolus seul')])
        source=data['sources'][stage['td']]
        sourceurl='../origin/'+source['path']
        opened=' open' if index==0 else ''
        stages.append(f'''<details class="path-stage" id="{stage['id']}"{opened}><summary><span class="path-stage-label">Rappel {int(stage['td'])} / TD{int(stage['td'])}</span><strong>{bi(stage['title'],stage['fr_title'])}</strong><small>{len(stage['core'])} {bi('道核心题','exercices essentiels')}</small></summary><div class="path-stage-body"><p class="path-goal">{bi(stage['goal'],stage['goal_fr'])}</p><p class="sprint-refs"><a href="{esc(sourceurl)}" target="_blank" rel="noopener">{bi('本讲 Rappel 原课件','Rappel original')} · {source['pages']} p.</a></p>{''.join(units)}{exercise_choices}<fieldset class="path-stage-checks"><legend>{bi('自己勾选，确认已掌握','Cocher après vérification personnelle')}</legend>{checkpoints}</fieldset></div></details>''')
    for ref,item in data['exercises'].items():
        search.append({'id':'path-ex-'+ref.replace(':','-').replace('.','-'),'chapter':'final-summary','type':'exercise','title':'最短路径 TD'+ref+' '+item['zh'],'fr':'TD'+ref,'original_title':'TD'+ref,'text':item['zh']+' '+item['answer'],'fr_text':item['fr']+' '+item['answer_fr']})
    revision=hashlib.sha256(''.join(v['sha256'] for v in data['sources'].values()).encode()).hexdigest()[:12]
    intro=f'''<div class="path-intro"><p>{bi('最新主线：Rappel 内容必会，证明与 TD 同步推进。四份课件共 62 页合并为 18 个学习块；最短一遍先做 17 道核心题，均在各 TD 的前十题内，部分只做指定小问。','Nouvelle priorité : maîtriser les Rappels, avec preuves et TD en parallèle. Les 62 diapositives sont regroupées en 18 unités ; un premier passage de 17 exercices essentiels, tous parmi les dix premiers, parfois limité aux sous-questions précisées.')}</p><p>{bi('每块按“知识 → 展开短证明或定义验证 → 独立做题 → 核对”前进。公式与黑箱定理的用法仍必会；C 档证明、复杂谱分解、Box–Muller 构造、耦合反例与 Kaoyan 不进入本路径。课件封面、目标页和结尾检查由各讲导读承接。','Suivre notions, preuve courte ou vérification, résolution autonome, puis correction. Les formules et théorèmes utilisables restent à connaître ; exclure preuves C, diagonalisation complexe, Box–Muller, couplages élaborés et Kaoyan. Les pages de couverture, objectifs et contrôles finaux sont reprises dans les introductions.')}</p><p>{bi('掌握标准：能说清条件和公式，证明能脱稿写出主线，核心题能独立完成。同型题无需全部刷完；卡住时再做下方列出的巩固题。','Critère : énoncer hypothèses et formules, restituer le mécanisme de preuve et résoudre seul les essentiels. Les exercices de même type sont des renforts à utiliser seulement en cas de blocage.')}</p></div>'''
    nav='<nav class="path-stage-nav" aria-label="最短复习路径">'+''.join(f'<a href="#{s["id"]}">Rappel {int(s["td"])} · TD{int(s["td"])}</a>' for s in data['stages'])+'</nav>'
    progress=f'<div class="path-progress"><strong>{bi("复习进度（本浏览器保存）","Progression enregistrée dans ce navigateur")}</strong><output data-path-progress aria-live="polite"></output></div>'
    html=f'<div class="shortest-path" data-path-revision="{revision}">{intro}{nav}{progress}{"".join(stages)}</div>'
    return html,search,data
