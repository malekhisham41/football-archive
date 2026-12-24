import re
lines = open('/workspace/src/ec200405.txt', encoding='utf-8').read().split('\n')
for i, l in enumerate(lines):
    if l.strip().startswith('Final ('):
        print(i, repr(l.strip()))
        for k in range(i, i + 5):
            print('   ', repr(lines[k][:80]))
        break
