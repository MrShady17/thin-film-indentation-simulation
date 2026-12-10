import os
import subprocess
import itertools

HERE = os.path.dirname(os.path.abspath(__file__))
GEN  = os.path.join(HERE, 'bubble_Hetz_V3_light.py')

sigma_list  = [800., 1200., 1400.]          # MPa
indent_list = [0.0015, 0.00225, 0.003]      # mm

CPUS = 2

def done(workdir, name):
    try:
        return 'COMPLETED SUCCESSFULLY' in open(os.path.join(workdir, name + '.sta')).read()
    except IOError:
        return False

for s, d in itertools.product(sigma_list, indent_list):

    name = 'sig%dind%dnm' % (int(s), int(round(d * 1e6)))
    wd   = os.path.join(HERE, name)

    if not os.path.isdir(wd):
        os.makedirs(wd)

    if done(wd, name):
        print('--- %s : deja calcule, on saute' % name)
        continue

    rc = subprocess.call('abaqus python "%s" %g %g %s' % (GEN, s, d, name),
                         shell=True, cwd=wd)
    if rc != 0:
        print('!!! echec generation %s' % name)
        continue

    subprocess.call('abaqus job=%s input=%s.inp cpus=%d interactive ask_delete=OFF'
                    % (name, name, CPUS), shell=True, cwd=wd)