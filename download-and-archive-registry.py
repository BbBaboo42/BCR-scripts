#!/usr/bin/python3

import os
import subprocess
from alive_progress import alive_it
import urllib.request
from pathlib import Path
from urllib.parse import urlparse
import tarfile

bazel_module_urls = subprocess.run(
    ["bazel", "run", "//tools:print_all_src_urls"], capture_output=True, cwd='bazel-central-registry')

module_url_lines = bazel_module_urls.stdout.decode("utf-8").splitlines()

downloads_folder = "downloads"
os.makedirs(downloads_folder, exist_ok=True)
os.chdir(downloads_folder)

new_modules = []

for module_url in alive_it(module_url_lines):
    module_path = f'{urlparse(module_url).netloc}/{urlparse(module_url).path[1:]}'

    if (Path(module_path).exists()):
        continue

    new_modules.append(module_url)

os.chdir("../")
new_downloads_folder = "new_downloads"
os.makedirs(new_downloads_folder, exist_ok=True)
os.chdir(new_downloads_folder)

for module_url in alive_it(new_modules):
    module_path = f'{urlparse(module_url).netloc}/{urlparse(module_url).path[1:]}'
    os.makedirs(Path(module_path).parent, exist_ok=True)
    try:
        urllib.request.urlretrieve(module_url, module_path)
    except:
        print(f'couldn\'t download {module_path}')


os.chdir("../")
with tarfile.open('bazel-central-registry.tar.gz', "w:gz") as tar:
    tar.add('bazel-central-registry', arcname='bazel-central-registry')

with tarfile.open(f'{new_downloads_folder}.tar.gz', "w:gz") as tar:
    tar.add(Path(new_downloads_folder), arcname='new_downloads')