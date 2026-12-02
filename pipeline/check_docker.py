"""Step 5. Check each cloned repo for Docker usage and add columns to the CSV:
  readme_docker  yes        README gives Docker instructions for running the repo's code
                 dependency Docker only used for an external dependency (simulator, database)
                 planned    Docker mentioned only as a to-do
                 no         README does not mention Docker (or only incidentally)
                 no_readme  no README at the repo root
  docker_files   container files found anywhere in the repo (Dockerfile, docker-compose, .devcontainer)
  own_docker     True if a container file is at the repo root or in a top-level *docker*/, .devcontainer/
                 or .github/ folder, i.e. belongs to the repo itself rather than to bundled third-party code
The keyword match is overridden by curation.DOCKER_MANUAL (repo folder -> value)."""
import re
import pandas as pd
from common import CSV, curation, readme_text, walk_files

MANUAL = curation('DOCKER_MANUAL', {})
CONTAINER = re.compile(r'^(Dockerfile.*|.*\.Dockerfile|.*\.dockerfile|docker-compose.*\.ya?ml|compose\.ya?ml|devcontainer\.json)$', re.I)
OWN = re.compile(r'^([^/]+|([^/]*docker[^/]*|\.devcontainer|\.github)/.+)$', re.I)  # also seq_docker/, ros_kinetic_docker/

def readme_docker(d):
    if d in MANUAL:
        return MANUAL[d]
    t = readme_text(d)
    return 'no_readme' if t is None else ('yes' if re.search(r'docker', t, re.I) else 'no')

def docker_files(d):
    return ';'.join(sorted(rel for rel, _ in walk_files(d) if CONTAINER.match(rel.rsplit('/', 1)[-1])))

k = pd.read_csv(CSV, dtype={'ros_packages': 'Int64'})  # keep step 6's counts as integers
k['readme_docker'] = k.repo_folder.map(lambda d: readme_docker(d) if isinstance(d, str) else '')
k['docker_files'] = k.repo_folder.map(lambda d: docker_files(d) if isinstance(d, str) else '')
k['own_docker'] = k.docker_files.map(lambda s: isinstance(s, str) and any(OWN.match(f) for f in s.split(';') if f))
k.to_csv(CSV, index=False)
c = k[k.clone_status == 'cloned']
print(pd.crosstab(c.readme_docker, c.own_docker, rownames=['readme_docker'], colnames=['own docker files']))
