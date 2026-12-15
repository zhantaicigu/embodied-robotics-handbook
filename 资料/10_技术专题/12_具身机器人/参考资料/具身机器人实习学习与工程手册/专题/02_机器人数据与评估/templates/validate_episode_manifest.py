"""Limited checks for this report's reference manifest; not a robot dataset validator."""
from pathlib import Path
import argparse,hashlib,json,sys
sys.stdout.reconfigure(encoding='utf-8')
try:
 import jsonschema
except ModuleNotFoundError:
 # Development-only target, excluded from the delivered ZIP. Users install requirements.txt.
 sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'qa/python_deps'))
 try:import jsonschema
 except ModuleNotFoundError:raise SystemExit('缺少jsonschema，请先 python -m pip install -r requirements.txt')

def load(path):
 def invalid_constant(x):raise ValueError('non-finite JSON value: '+x)
 return json.loads(Path(path).read_text(encoding='utf-8'),parse_constant=invalid_constant)

def validate(manifest_path,base_dir,split_registry=None):
 errors=[];blockers=[];root=Path(base_dir).resolve()
 try:
  m=load(manifest_path);schema=load(Path(__file__).with_name('episode_manifest.schema.json'))
  schema_errors=sorted(jsonschema.Draft202012Validator(schema).iter_errors(m),key=lambda e:str(list(e.path)))
  for e in schema_errors:errors.append('schema '+'.'.join(map(str,e.path))+': '+e.message)
  if schema_errors:return dict(limited_checks='FAIL',release_ready=False,errors=errors,release_blockers=['schema_not_valid'])
  start,end=m['start_time_ns'],m['end_time_ns']
  if end<=start:errors.append('end_time_ns must be greater than start_time_ns')
  last_end=None
  for i,s in enumerate(m['segments']):
   if not start<=s['start_time_ns']<s['end_time_ns']<=end:errors.append(f'segment {i}: invalid/outside episode interval')
   if last_end is not None and s['start_time_ns']<last_end:errors.append(f'segment {i}: overlapping control intervals')
   last_end=s['end_time_ns']
  seen=set()
  for f in m['files']:
   rel=Path(f['path'])
   if rel.is_absolute() or '..' in rel.parts:errors.append('file path must be a contained relative path: '+f['path']);continue
   p=(root/rel).resolve()
   if not p.is_relative_to(root):errors.append('resolved path escaped base directory: '+f['path']);continue
   if p in seen:errors.append('duplicate file entry: '+f['path'])
   seen.add(p)
   if not p.is_file():errors.append('missing file: '+f['path']);continue
   if p.stat().st_size!=f['bytes']:errors.append('bytes mismatch: '+f['path'])
   if hashlib.sha256(p.read_bytes()).hexdigest()!=f['sha256']:errors.append('sha256 mismatch: '+f['path'])
  if split_registry:
   reg=load(split_registry);groups=reg.get('groups') if isinstance(reg,dict) else None
   if not isinstance(groups,list):errors.append('split registry groups must be an array')
   else:
    group_splits={};episode_groups={};matched=False
    for g in groups:
     if not isinstance(g,dict) or not isinstance(g.get('group_id'),str) or g.get('split') not in ['train','validation','test','holdout','unassigned'] or not isinstance(g.get('episode_ids'),list):
      errors.append('invalid split registry group');continue
     key=g['group_id'];split=g['split']
     if key in group_splits and group_splits[key]!=split:errors.append('group crosses splits: '+key)
     group_splits[key]=split
     for eid in g['episode_ids']:
      if not isinstance(eid,str):errors.append('episode id in split registry must be a string');continue
      if eid in episode_groups:errors.append('episode listed more than once in registry: '+eid)
      episode_groups[eid]=(key,split)
      if eid==m['episode_id']:
       matched=True
       if (key,split)!=(m['split']['group_id'],m['split']['name']):errors.append('manifest and split registry assignment differ')
    if not matched:errors.append('episode absent from split registry')
    if reg.get('version')!=m['split']['registry_version']:errors.append('split registry version differs')
  if m['synthetic_example']:blockers.append('synthetic_example_not_real_measurement')
  if m['quality']['automatic_checks']!='pass':blockers.append('automatic_checks_not_pass')
  if m['quality']['human_review']!='pass':blockers.append('human_review_not_pass')
  if m['quality']['release_state'] not in ['approved','released']:blockers.append('release_state_not_approved')
  if m['quality']['rights_review']!='recorded_approved':blockers.append('rights_review_not_recorded_approved')
  if not m['quality']['task_thresholds_frozen']:blockers.append('task_thresholds_not_frozen')
  if errors:blockers.append('limited_checks_failed')
  # These flags are only declarations in a manifest, not independent evidence verification.
  return dict(limited_checks='FAIL' if errors else 'PASS',release_ready=not blockers,
   release_ready_meaning='仅表示本清单中的状态声明一致且有限检查通过；不是物理/法规/质量认证',
   errors=errors,release_blockers=blockers,
   unchecked=['true_sensor_timing','calibration_accuracy','action_physical_semantics','media_content','near_duplicate_content','human_review_evidence','task_success','rights_documents'])
 except (ValueError,TypeError,OSError,KeyError) as e:
  return dict(limited_checks='FAIL',release_ready=False,errors=[str(e)],release_blockers=['invalid_input'])

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('manifest');p.add_argument('--base-dir',default='.');p.add_argument('--split-registry');p.add_argument('--require-release-ready',action='store_true');a=p.parse_args()
 result=validate(a.manifest,a.base_dir,a.split_registry);print(json.dumps(result,ensure_ascii=False,indent=2))
 return 1 if result['limited_checks']!='PASS' else (2 if a.require_release_ready and not result['release_ready'] else 0)
if __name__=='__main__':raise SystemExit(main())