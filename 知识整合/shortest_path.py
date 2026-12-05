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
        for unit in stage['units']:
            fields=['zh_def','fr_def','zh_results','fr_results','check','check_fr']
            if any(not unit.get('foundation',{}).get(key,'').strip() for key in fields):
                raise ValueError('Missing definitions or theorem statements: '+unit['id'])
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
    from td6_training import render as render_training
    training,training_search,training_data=render_training(base,evidence)
    proofs={entry['key']:entry for chapter in scope['proofs']['chapters'] for entry in chapter['entries']}
    prose={}
    for stage in data['stages']:
        for unit in stage['units']:
            for lang in ['zh','fr']:
                prose[unit['id']+'/'+lang]=unit[lang]
                for kind in ['def','results']:
                    prose[unit['id']+'/'+lang+'_'+kind]=unit['foundation'][lang+'_'+kind]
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
        units=[];stage_proofs=[];stage_practice=[]
        for unit in stage['units']:
            refs=' '.join(source_link(stage['td'],p) for p in unit['pages'])
            refs+=' '+' '.join(source_link(x['td'],x['page']) for x in unit.get('extra_sources',[]))
            special=''
            if unit.get('special'):
                sp=unit['special']
                special=f'<div class="rappel-case"><h5>{bi(sp["title"],sp["fr_title"])}</h5>{columns(markup[unit["id"]+"/special/zh"],markup[unit["id"]+"/special/fr"])}</div>'
            knowledge=f'<div class="final-columns"><div class="final-prose final-zh" lang="zh-CN"><div class="final-language">中文</div>{markup[unit["id"]+"/zh"]}</div><div class="final-prose final-fr" lang="fr"><div class="rappel-source"><h5>{esc(unit["fr_title"])}</h5><div class="rappel-source-body">{markup[unit["id"]+"/fr"]}</div></div></div></div>'
            definitions=columns(markup[unit['id']+'/zh_def'],markup[unit['id']+'/fr_def'])
            statements=columns(markup[unit['id']+'/zh_results'],markup[unit['id']+'/fr_results'])
            foundation=f'<section class="path-definition"><h5>{bi("定义：先认识对象", "Définitions : identifier les objets")}</h5>{definitions}</section><section class="path-statements"><h5>{bi("命题／定理：条件与结论", "Propriétés et théorèmes : hypothèses et conclusions")}</h5>{statements}</section>'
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
                actions=f'<div class="path-proof-actions"><a class="proof-original-link" href="{anchor("proofs",key)}" aria-label="{esc(key)} · 原文对照 / Texte original">{bi("原文对照", "Texte original")}</a><label class="proof-read-label"><input type="checkbox" data-proof-read="{esc(key)}" aria-label="{esc(key)} · 已读 / Lu"><span>{bi("已读 √", "Lu √")}</span></label></div>'
                proof_blocks.append(f'<div class="path-proof-item" data-proof-key="{esc(key)}">{actions}<details class="path-proof" id="path-proof-{key.replace(".","-")}"><summary>{bi("同步练证明", "Preuve en parallèle")} · {bi(title,entry["title"])}</summary>{body}<p class="path-proof-source"><a href="{anchor("proofs",key)}">{bi("原证明卡片及 PDF 来源", "Fiche source et PDF")}</a></p></details></div>')
            units.append(f'''<section class="path-unit" id="{unit['id']}"><header><h4>{bi(unit['title'],unit['fr_title'])}</h4><p class="sprint-refs">{refs}</p></header>{foundation}{special}<p class="path-checkpoint"><strong>{bi('基础过关','Vérifier les bases')}</strong> {bi(unit['foundation']['check'],unit['foundation']['check_fr'])}</p></section>''')
            stage_proofs.extend(proof_blocks)
            application=f'<details class="path-application" id="path-application-{unit["id"]}"><summary>{bi("理解与应用说明（基础熟悉后再看）", "Compréhension et applications, après les bases")} · {bi(unit["title"],unit["fr_title"])}</summary>{knowledge}</details>'
            stage_practice.append(application+''.join(exercise(ref) for ref in unit.get('exercises',[])))
            search.append({'id':unit['id'],'chapter':'final-summary','type':'exercise','title':'最短路径 '+unit['title'],'fr':unit['fr_title'],'original_title':unit['fr_title'],'text':'最短路径 定义 命题 Rappel'+str(int(stage['td']))+' TD'+str(int(stage['td']))+' '+unit['title']+' '+unit['foundation']['zh_def']+' '+unit['foundation']['zh_results']+' '+unit['zh'],'fr_text':'Parcours minimal définitions théorèmes Rappel'+str(int(stage['td']))+' '+unit['fr_title']+' '+unit['foundation']['fr_def']+' '+unit['foundation']['fr_results']+' '+unit['fr']})
        rows=''.join(f'<tr><th>{reference(stage["td"]+":1."+str(n),evidence)}</th><td>{bi(stage["td"]+":1."+str(n)+" · "+data["triage"][stage["td"]][n-1],data["triage_fr"][stage["td"]][n-1])}</td></tr>' for n in range(1,11))
        exercise_choices=f'<details class="path-triage"><summary>{bi("前十题逐题取舍：同型巩固与跳过的小问", "Choix dans les dix premiers : renforts et exclusions")}</summary><div class="sprint-table-wrap"><table class="sprint-table"><tbody>{rows}</tbody></table></div></details>'
        checkpoints=''.join(f'<label><input type="checkbox" data-path-check="{stage["td"]}-{key}"><span>{bi(zh,fr)}</span></label>' for key,zh,fr in [('knowledge','定义能解释，命题的条件和结论能说清','Définitions, hypothèses et conclusions restituées'),('proof','本讲证明能复现／定义验证会写','Preuves ou vérifications reproduites'),('exercise','本讲核心题能独立做','Exercices essentiels résolus seul')])
        source=data['sources'][stage['td']]
        sourceurl='../origin/'+source['path']
        opened=' open' if index==0 else ''
        if not stage_proofs:
            verify_zh='本讲从条件期望定义验证原子平均公式：候选变量在各原子上常值，故可测；在每个原子上的积分与 X 相同，有限求和得到所有信息事件上的积分相同。再取 A=Ω，得到全期望；内层已对较粗信息可测时，增加条件不改变它。这里练这些短推理，不增加长理论证明。'
            verify_fr='Vérifier la moyenne sur atomes par la définition : le candidat est mesurable car constant sur les atomes ; ses intégrales coïncident avec celles de X sur chaque atome, puis sur leurs unions. Prendre A=Ω donne l’espérance totale. Une variable déjà mesurable pour une information plus grossière reste connue sous une information plus fine. Travailler ces raisonnements courts, sans nouvelle longue preuve.'
            stage_proofs=['<div class="path-verification">'+columns('<p>'+esc(verify_zh)+'</p>','<p>'+esc(verify_fr)+'</p>')+'</div>']
        stages.append(f'''<details class="path-stage" id="{stage['id']}"{opened}><summary><span class="path-stage-label">Rappel {int(stage['td'])} / TD{int(stage['td'])}</span><strong>{bi(stage['title'],stage['fr_title'])}</strong><small>{bi('定义与命题优先','Définitions et énoncés d’abord')}</small></summary><div class="path-stage-body"><p class="path-goal">{bi(stage['goal'],stage['goal_fr'])}</p><p class="sprint-refs"><a href="{esc(sourceurl)}" target="_blank" rel="noopener">{bi('本讲 Rappel 原课件','Rappel original')} · {source['pages']} p.</a></p><section class="path-foundations"><h3>{bi('先复习本讲的基础定义和命题','D’abord : définitions et énoncés du rappel')}</h3>{''.join(units)}</section><section class="path-proof-phase"><h3>{bi('基础清楚后，再复习证明','Ensuite : les preuves')}</h3>{''.join(stage_proofs)}</section><section class="path-practice-phase"><h3>{bi('最后：应用说明与 TD 练习','Enfin : applications et exercices TD')}</h3>{''.join(stage_practice)}</section>{exercise_choices}<fieldset class="path-stage-checks"><legend>{bi('自己勾选，确认已掌握','Cocher après vérification personnelle')}</legend>{checkpoints}</fieldset></div></details>''')
    for ref,item in data['exercises'].items():
        search.append({'id':'path-ex-'+ref.replace(':','-').replace('.','-'),'chapter':'final-summary','type':'exercise','title':'最短路径 TD'+ref+' '+item['zh'],'fr':'TD'+ref,'original_title':'TD'+ref,'text':item['zh']+' '+item['answer'],'fr_text':item['fr']+' '+item['answer_fr']})
    revision=hashlib.sha256(''.join(v['sha256'] for v in data['sources'].values()).encode()).hexdigest()[:12]
    intro=f'''<div class="path-intro"><p>{bi('先复习基础，而不是先学做题套路。每个 Rappel 都先集中列出定义，再完整陈述命题／定理的条件与结论。明确“对象是什么、结论在什么条件下成立”，之后才进入证明和 TD。','Commencer par les bases. Chaque Rappel présente d’abord les définitions, puis les hypothèses et conclusions des propriétés et théorèmes. Comprendre les objets et les énoncés avant les preuves et les exercices.')}</p><p>{bi('四份课件共 62 页整理为 18 个基础块，分别采用“定义 → 命题／定理”的中法对照。每讲基础复习之后，复用相关证明，再做选定的 17 道前十题内核心题。原来的应用说明默认折叠，可在基础熟悉后查看。','Les 62 diapositives donnent 18 unités de base bilingues, chacune séparant définitions et énoncés. Les preuves puis 17 exercices essentiels parmi les dix premiers viennent après les bases de chaque rappel. Les explications d’application sont repliées par défaut.')}</p><p>{bi('高难完整证明、复杂谱分解、Box–Muller 构造、耦合反例与 Kaoyan 仍排除。进度由“定义和陈述能说清 → 证明能复现 → 题能独立做”三个标准记录。','Les longues preuves difficiles, diagonalisations complexes, Box–Muller, couplages élaborés et Kaoyan restent exclus. La progression distingue restitution des définitions et énoncés, preuves, puis exercices autonomes.')}</p></div>'''
    intro='<div class="path-intro"><p>'+bi('新增 TD6：没有配套 Rappel，先直接训练第一部分前十题。下方有逐题起手建议、易错点和折叠核对；四份 Rappel 仍按“定义与命题 → 证明 → 做题”的顺序复习。','Nouveau TD6 : sans Rappel associé, commencer directement par les dix premiers exercices de la partie 1, avec indications et vérifications repliées. Les quatre Rappels conservent l’ordre définitions et énoncés, preuves, puis exercices.')+'</p></div>'+intro
    nav='<nav class="path-stage-nav" aria-label="最短复习路径"><a href="#'+training_data['id']+'">'+bi('TD6 · 做题训练','TD6 · Entraînement')+'</a>'+''.join(f'<a href="#{s["id"]}">Rappel {int(s["td"])} · TD{int(s["td"])}</a>' for s in data['stages'])+'</nav>'
    progress=f'<div class="path-progress"><strong>{bi("复习进度（本浏览器保存）","Progression enregistrée dans ce navigateur")}</strong><output data-path-progress aria-live="polite"></output></div>'
    html=f'<div class="shortest-path" data-path-revision="{revision}">{intro}{nav}{progress}{training}{"".join(stages)}</div>'
    return html,training_search+search,data
