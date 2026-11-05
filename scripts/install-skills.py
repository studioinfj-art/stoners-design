#!/usr/bin/env python3
"""Install without replacing existing skills, or prepare individual Claude chat uploads.
Usage: python3 scripts/install-skills.py claude starter
       python3 scripts/install-skills.py codex all
       python3 scripts/install-skills.py claude-zip design-review
An optional third argument sets a custom destination folder.
"""
from pathlib import Path
import json,os,re,shutil,sys,tempfile,zipfile
ROOT=Path(__file__).resolve().parent.parent
TEXT={'.md','.json','.py','.sh','.js','.mjs','.cjs','.ts','.tsx','.jsx','.yaml','.yml','.txt','.html','.css','.toml','.svg','.csv'}

def selected_skills(choice):
    entries=json.loads((ROOT/'skill-catalog.json').read_text())['skills']
    selected=entries if choice=='all' else [e for e in entries if (e['starter'] if choice=='starter' else e['name']==choice)]
    if not selected:raise SystemExit('Unknown selection. Use starter, all, or a name from SKILLS.md.')
    return selected

def copy_skill(entry,target,mode,destination):
    name=entry['name']
    shutil.copytree(ROOT/'skills'/name,target)
    for p in target.rglob('*'):
        if not p.is_file() or p.suffix.lower() not in TEXT:continue
        try:text=p.read_text()
        except UnicodeDecodeError:continue
        updated=text
        for prefix in ['~/.codex/skills/','~/.claude/skills/','$CODEX_HOME/skills/']:
            updated=updated.replace(prefix,str(destination)+'/')
        if mode=='claude-zip' and p==target/'SKILL.md':
            body=re.sub(r'^---\s*\n.*?\n---\s*\n','',updated,count=1,flags=re.S)
            description=re.sub(r'\s+',' ',entry['description']).removeprefix('For design and frontend tasks: ')
            if len(description)>195:description=description[:192].rsplit(' ',1)[0]+'...'
            updated='---\nname: '+name+'\ndescription: '+json.dumps(description,ensure_ascii=False)+'\n---\n\n'+body
        if updated!=text:p.write_text(updated)

def main():
    if len(sys.argv)<2 or sys.argv[1] not in {'claude','codex','claude-zip'}:
        print(__doc__);return
    mode=sys.argv[1];choice=sys.argv[2] if len(sys.argv)>2 else 'starter';selected=selected_skills(choice)
    if mode=='claude-zip':
        destination=Path(sys.argv[3]).expanduser().resolve() if len(sys.argv)>3 else ROOT/'dist/claude-upload'
        destination.mkdir(parents=True,exist_ok=True)
        created=skipped=0
        for entry in selected:
            archive=destination/(entry['name']+'.zip')
            if archive.exists():skipped+=1;continue
            with tempfile.TemporaryDirectory() as temp:
                source=Path(temp)/entry['name']
                copy_skill(entry,source,mode,Path('/home/user/.claude/skills'))
                with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED) as z:
                    for p in sorted(source.rglob('*')):
                        if p.is_file():z.write(p,entry['name']+'/'+str(p.relative_to(source)))
            created+=1
        print(json.dumps({'created_zips':created,'skipped_existing':skipped,'destination':str(destination)}));return
    default=Path.home()/'.claude/skills' if mode=='claude' else Path(os.environ.get('CODEX_HOME',str(Path.home()/'.codex')))/'skills'
    destination=Path(sys.argv[3]).expanduser().resolve() if len(sys.argv)>3 else default
    destination.mkdir(parents=True,exist_ok=True);installed=skipped=0
    for entry in selected:
        target=destination/entry['name']
        if target.exists() or target.is_symlink():skipped+=1;continue
        copy_skill(entry,target,mode,destination);installed+=1
    print(json.dumps({'installed':installed,'skipped_existing':skipped,'destination':str(destination)}))
    print('Open a fresh session. External tools, accounts and script dependencies require their own setup.')
if __name__=='__main__':main()
