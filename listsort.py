# Quick sorting method, taking file names and keywords to create folders and sort files in current directories into newly created ones
# Note: doesn't currently handle files with multiple keywords: first listed takes precedence
import os

directories_str = input('Provide comma-separated keywords to sort by (e.g. "one, two, three"):')
directories = [d.strip() for d in directories_str.split(',')] 

for d_i in directories:

    print(f'Processing {d_i}...')
    if not os.path.exists(d_i):
        os.mkdir(d_i)

    for filename_i in os.listdir():
        if os.path.isfile(filename_i) and d_i in filename_i:
            os.rename(filename_i, os.path.join(d_i, filename_i)

print('Completed.')


