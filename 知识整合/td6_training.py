"""Exercise-led TD6 supplement; no invented Rappel or prerequisite stage."""
import json

from final_summary import typeset_prose
from td_priority import bi,columns,esc,reference


def render(base,evidence):
    data=json.loads((base/'content/td6-training.json').read_text(encoding='utf-8'))
    items=data['exercises']
    expected={f'06:1.{n}' for n in range(1,11)}
    if len(items)!=10 or {item['ref'] for item in items}!=expected:
        raise ValueError('TD6 training must cover each of the first ten exercises once')
    assigned=[ref for group in data['rounds'] for ref in group['refs']]
    if len(assigned)!=10 or set(assigned)!=expected:
        raise ValueError('TD6 training order must assign each exercise once')
    prose={item['ref']+'/'+field:item[field] for item in items for field in ['zh','fr','answer','answer_fr']}
    markup=typeset_prose(base,prose)
    blocks=[];search=[]
    for item in items:
        ref=item['ref']
        identifier='path-ex-'+ref.replace(':','-').replace('.','-')
        body=columns(markup[ref+'/zh'],markup[ref+'/fr'])
        answer=columns(markup[ref+'/answer'],markup[ref+'/answer_fr'])
        blocks.append(f'''<section class="path-exercise path-training-exercise" id="{identifier}"><h5>{reference(ref,evidence)} · {bi(item['title'],item['fr_title'])}<span>{esc(item['level'])} · {bi(item['priority'],item['priority_fr'])}</span></h5>{body}<details class="path-answer"><summary>{bi('先独立做，再看提示与核对','Essayer seul avant les indications et la vérification')}</summary>{answer}</details></section>''')
        search.append({'id':identifier,'chapter':'final-summary','type':'exercise','title':'TD6 '+ref.split(':')[1]+' '+item['title'],'fr':'TD6 '+ref.split(':')[1]+' '+item['fr_title'],'original_title':item['fr_title'],'text':'TD6 做题训练 '+item['title']+' '+item['zh']+' '+item['answer'],'fr_text':'TD6 entraînement '+item['fr_title']+' '+item['fr']+' '+item['answer_fr']})
    rounds=[]
    for group in data['rounds']:
        jumps=' '.join(f'<a href="#path-ex-{ref.replace(":","-").replace(".","-")}">1.{ref.split(".")[-1]}</a>' for ref in group['refs'])
        rounds.append(f'<li><strong>{bi(group["title"],group["fr_title"])}</strong><div class="sprint-refs">{jumps}</div><p>{bi(group["zh"],group["fr"])}</p></li>')
    checks=''.join(f'<label><input type="checkbox" data-path-check="06-{key}"><span>{bi(zh,fr)}</span></label>' for key,zh,fr in [
        ('exercise','前十题的基础计算能独立做，1.5 先完成 (1)(2)','Calculs de base des dix premiers exercices résolus seul, avec 1.5(1)(2)'),
        ('reasoning','1.3 无记忆短证与 1.9 方差推理能写出','Raisonnements courts de 1.3 et 1.9 reproduits')])
    source=evidence['sources']['06']
    html=f'''<details class="path-stage path-training" id="{data['id']}" open><summary><span class="path-stage-label">TD6</span><strong>{bi(data['title'],data['fr_title'])}</strong><small>{bi('直接做题训练','Entraînement direct')}</small></summary><div class="path-stage-body"><p class="path-goal">{bi(data['goal'],data['goal_fr'])}</p><p class="sprint-refs"><a href="../origin/{esc(source['path'])}" target="_blank" rel="noopener">{bi('TD6 原题','Énoncés du TD6')} · {source['pages']} p.</a></p><div class="path-training-order"><h3>{bi('建议训练顺序','Ordre conseillé')}</h3><ol>{''.join(rounds)}</ol><p>{bi(data['scope'],data['scope_fr'])}</p></div><h3>{bi('逐题训练：起手步骤与易错点','Par exercice : départ et erreurs à éviter')}</h3>{''.join(blocks)}<fieldset class="path-stage-checks"><legend>{bi('自己勾选，确认已掌握','Cocher après vérification personnelle')}</legend>{checks}</fieldset></div></details>'''
    return html,search,data
