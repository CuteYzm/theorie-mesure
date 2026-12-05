"""Refresh the coded final review without rebuilding unchanged TeX course assets."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil

from render import final_review_markup, course_chapter_shell
from td_priority import TD_FILES, MOCK_FILE
from web_export import write_resource

BASE = Path(__file__).resolve().parent
ROOT = BASE.parent


def refresh(folder):
    config_path = BASE / 'course.json'
    config = json.loads(config_path.read_text(encoding='utf-8'))
    previous = config['version']
    config['version'], config['updated'], config['repository_release'] = '1.9.3', '2026-12-06', '1.9.3'
    for key, filename in TD_FILES.items():
        label,fr_label=(('TD6 原题','TD6 — énoncés') if key=='06' else (f'TD{int(key)} 题解',f'TD{int(key)} — corrigé'))
        config['sources']['final-td'+key] = {'path':'概率论期末/td/'+filename,'label':label,'fr_label':fr_label,'kind':'期末 TD','fr_kind':'TD de probabilités','pages':{'06':18,'07':39,'08':41,'09':27,'10':28}[key]}
    config['sources']['final-mock'] = {'path':'概率论期末/'+MOCK_FILE,'label':'概率论期末模拟卷（工作版）','fr_label':'Sujet blanc de probabilités — version de travail','kind':'模拟卷','fr_kind':'Sujet blanc','pages':2}
    from shortest_path import load as load_path
    path_data=load_path(BASE)
    for td, item in path_data['sources'].items():
        config['sources']['final-rappel'+td]={'path':item['path'],'pages':item['pages'],'label':f'Rappel{int(td)} 习题课课件','fr_label':f'Rappels du TD{int(td)}','kind':'期末必会主线','fr_kind':'Rappel prioritaire'}
    zh_note = '最短复习路径加入 TD6 前十题的中法做题训练，按热身、密度与变换、矩与常见律安排；1.5(3) 二轮补充，无配套 Rappel，不增加基础课阶段。'
    fr_note = 'Ajout du TD6 au parcours minimal : conseils bilingues pour les dix premiers exercices, étapes et vérifications ; 1.5(3) au second passage, sans Rappel ni nouvelle phase de cours.'
    if zh_note not in config['release_notes']:
        config['release_notes'].insert(0,zh_note)
        config['release_notes_fr'].insert(0,fr_note)
    config_path.write_text(json.dumps(config,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    web_config = json.loads(json.dumps(config))
    for source in web_config['sources'].values():
        source['path'] = '../origin/' + source['path'].removeprefix('origin/').removeprefix('../origin/')
    target = folder / 'index.html'
    source = target.read_text(encoding='utf-8')
    navigation, section = final_review_markup(BASE,web_config,folder)
    start = source.index('<section class="chapter final-summary"')
    next_section = re.search(r'<section class="chapter(?:\s|")', source[start+40:])
    if not next_section:
        raise ValueError('Cannot find the section after final review')
    end = start+40+next_section.start()
    if not source[start:end].rstrip().endswith('</section>'):
        raise ValueError('Unexpected final-review shell boundary')
    source = source[:start] + section + '\n' + source[end:]
    # Earlier incremental builds matched only "chapter " and swallowed the
    # plain "chapter" shells. Restore missing shells from the shared renderer.
    missing=[ch for ch in config['chapters'] if not re.search(r'<section\b[^>]*\bid="'+re.escape(ch['id'])+r'"',source)]
    if missing:
        resource_start=source.index('<section class="chapter resources"')
        source=source[:resource_start]+''.join(course_chapter_shell(ch) for ch in missing)+source[resource_start:]
    assert all(re.search(r'<section\b[^>]*\bid="'+re.escape(ch['id'])+r'"',source) for ch in config['chapters']),'Missing course chapter shells'
    nav_pattern = r'<a class="nav-link" href="#final-summary">.*?</a>(?:<a class="nav-link(?: [^"]*)?" href="#final-(?:shortest|sprint)">.*?</a>)*'
    source, count = re.subn(nav_pattern,lambda _:navigation,source,count=1,flags=re.S)
    if count != 1:
        raise ValueError('Missing final-review navigation')
    manifest_path = folder / 'resource-manifest.json'
    manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
    old_style = (folder / manifest['style']['url']).read_text(encoding='utf-8')
    font_css = old_style.split('\n',1)[0]
    css = font_css + '\n' + '\n'.join((BASE/p).read_text(encoding='utf-8') for p in ['assets/style.css','assets/lazy.css','assets/web.css'])
    style = write_resource(folder,'styles',css,'css')
    script = write_resource(folder,'scripts',(BASE/'assets/web.js').read_text(encoding='utf-8'),'js')
    source = source.replace(manifest['style']['url'],style['url']).replace(manifest['script']['url'],script['url'])
    boot_match = re.search(r'(<script id="reader-config" type="application/json">)(.*?)(</script>)',source,re.S)
    boot = json.loads(boot_match[2]);boot.update(version=config['version'],updated=config['updated'])
    source = source[:boot_match.start(2)] + json.dumps(boot,ensure_ascii=False,separators=(',',':')) + source[boot_match.end(2):]
    source = source.replace('v'+previous,'v'+config['version'])
    target.write_text(source,encoding='utf-8',newline='\n')
    final_resource = re.search(r'data-final-resource="([^"]+)"',section)[1]
    raw = (folder/final_resource).read_bytes()
    manifest.update(version=config['version'],style=style,script=script,final_review={'url':final_resource,'sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw)})
    manifest_path.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    catalog_path = folder.parent / 'origin/index.json'
    catalog = json.loads(catalog_path.read_text(encoding='utf-8'))
    files = {x['path']:x for x in catalog['files']}
    for key in [*('final-td'+k for k in TD_FILES),'final-mock',*('final-rappel'+k for k in path_data['sources'])]:
        item = config['sources'][key];relative = Path(item['path'])
        original = ROOT/relative
        if not original.is_file():
            original = ROOT/'origin'/relative
        dest = folder.parent/'origin'/relative
        dest.parent.mkdir(parents=True,exist_ok=True)
        if original.resolve()!=dest.resolve():
            shutil.copyfile(original,dest)
        files['origin/'+relative.as_posix()] = {k:v for k,v in item.items() if k not in ['path','pages']}
        files['origin/'+relative.as_posix()].update(path='origin/'+relative.as_posix(),sha256=hashlib.sha256(dest.read_bytes()).hexdigest(),bytes=dest.stat().st_size)
    catalog.update(version=config['version'],updated=config['updated'],files=sorted(files.values(),key=lambda x:x['path']))
    catalog_path.write_text(json.dumps(catalog,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'version':config['version'],'final_review':manifest['final_review'],'style':style['url'],'script':script['url'],'sources':len(files)},ensure_ascii=False))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--folder',type=Path,default=ROOT/'site/reader')
    refresh(parser.parse_args().folder)
