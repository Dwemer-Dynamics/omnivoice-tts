"""Post-install step for ddistro_component: create the folders OmniVoice writes, writable by the web panel."""
import os
import stat

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

for folder in ("voices", "reports", "logs", "diagnostics", "model_cache/huggingface/hub"):
    os.makedirs(os.path.join(ROOT, folder), exist_ok=True)

# Apache's web panel edits these as another user, as ddistro_install.sh allows with chmod a+rwX.
for name in ("voices", "reports", "logs", "diagnostics", "model_cache", "languages", "config.json"):
    top = os.path.join(ROOT, name)
    paths = [top] if os.path.isfile(top) else [os.path.join(d, n) for d, ds, fs in os.walk(top) for n in [""] + ds + fs]
    for path in paths:
        if os.path.islink(path):
            continue
        mode = os.stat(path).st_mode
        extra = stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IWGRP | stat.S_IROTH | stat.S_IWOTH
        if stat.S_ISDIR(mode) or mode & stat.S_IXUSR:
            extra |= stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH
        os.chmod(path, mode | extra)
print("OmniVoice folders are ready.")
