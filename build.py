"""Writes info.plist and packs Aktar.alfredworkflow (a zip of the workflow folder)."""
import plistlib, zipfile, pathlib, json

VERSION = json.load(open("package.json"))["version"]
SF, RUN, NOTE, OPEN, FILEACT, HOTKEY = (
    "D1A0F7C2-0001-4A6B-9D10-AA0000000001",
    "D1A0F7C2-0002-4A6B-9D10-AA0000000002",
    "D1A0F7C2-0004-4A6B-9D10-AA0000000004",
    "D1A0F7C2-0005-4A6B-9D10-AA0000000005",
    "D1A0F7C2-0006-4A6B-9D10-AA0000000006",
    "D1A0F7C2-0007-4A6B-9D10-AA0000000007",
)

readme = open("README.md").read()

objects = [
    {   # aktar <query>: Upload Clipboard, then recent uploads.
        "uid": SF, "type": "alfred.workflow.input.scriptfilter", "version": 3,
        "config": {
            "keyword": "{var:keyword}", "withspace": True, "argumenttype": 1, "argumenttrimmode": 0,
            "title": "Aktar", "subtext": "Upload the clipboard, or search your uploads",
            "runningsubtext": "Asking Aktar…", "type": 8, "scriptfile": "src/history.js", "script": "",
            "scriptargtype": 1, "escaping": 0, "alfredfiltersresults": False, "alfredfiltersresultsmatchmode": 0,
            "queuemode": 1, "queuedelaycustom": 3, "queuedelaymode": 0, "queuedelayimmediatelyinitially": True,
        },
    },
    {   # Uploads (or passes a picked link through) and prints the link(s).
        "uid": RUN, "type": "alfred.workflow.action.script", "version": 2,
        "config": {"type": 8, "scriptfile": "src/upload.sh", "script": "", "scriptargtype": 1, "escaping": 0, "concurrently": False},
    },
    {"uid": NOTE, "type": "alfred.workflow.output.notification", "version": 1, "config": {"lastpathcomponent": False, "onlyshowifquerypopulated": True, "removeextension": False, "text": "{query}", "title": "Aktar"}},
    {"uid": OPEN, "type": "alfred.workflow.action.openurl", "version": 1, "config": {"browser": "", "spaces": "", "url": "{query}"}},
    {   # Upload with Aktar, on files in Alfred's file actions.
        "uid": FILEACT, "type": "alfred.workflow.trigger.action", "version": 1,
        "config": {"acceptsfiles": True, "acceptsmulti": 1, "filetypes": [], "name": "Upload with Aktar"},
    },
    {   # A hotkey (none set) that uploads the files selected in Finder.
        "uid": HOTKEY, "type": "alfred.workflow.trigger.hotkey", "version": 2,
        "config": {"action": 0, "argument": 1, "focusedappvariable": False, "focusedappvariablename": "", "hotkey": 0, "hotmod": 0, "leftcursor": False, "modsmode": 0, "relatedAppsMode": 0},
    },
]

connections = {
    SF: [
        {"destinationuid": RUN, "modifiers": 0, "modifiersubtext": "", "vitoclose": False},
        {"destinationuid": OPEN, "modifiers": 1048576, "modifiersubtext": "Open the link", "vitoclose": False},
    ],
    # upload.sh copies the links itself (only on success) and prints the notification's text.
    RUN: [{"destinationuid": NOTE, "modifiers": 0, "modifiersubtext": "", "vitoclose": False}],
    FILEACT: [{"destinationuid": RUN, "modifiers": 0, "modifiersubtext": "", "vitoclose": False}],
    HOTKEY: [{"destinationuid": RUN, "modifiers": 0, "modifiersubtext": "", "vitoclose": False}],
}

plist = {
    "bundleid": "com.getaktar.alfred",
    "name": "Aktar",
    "createdby": "Aktar",
    "category": "Productivity",
    "description": "Upload the clipboard or files to your own S3, Cloudflare R2 or Backblaze B2 bucket, and search your uploads",
    "webaddress": "https://getaktar.com",
    "version": VERSION,
    "readme": readme,
    "objects": objects,
    "connections": connections,
    "uidata": {
        SF: {"xpos": 40, "ypos": 40}, FILEACT: {"xpos": 40, "ypos": 200}, HOTKEY: {"xpos": 40, "ypos": 340},
        RUN: {"xpos": 300, "ypos": 160}, OPEN: {"xpos": 300, "ypos": 20},
        NOTE: {"xpos": 520, "ypos": 160},
    },
    "userconfigurationconfig": [
        {"type": "textfield", "variable": "keyword", "label": "Keyword", "description": "Type this in Alfred to upload the clipboard or search your uploads.", "config": {"default": "aktar", "placeholder": "aktar", "required": True, "trim": True}},
        {"type": "textfield", "variable": "aktar_path", "label": "aktar command", "description": "Leave empty to find it in /opt/homebrew/bin, /usr/local/bin or your PATH.", "config": {"default": "", "placeholder": "/opt/homebrew/bin/aktar", "required": False, "trim": True}},
    ],
    "variablesdontexport": [],
}

with open("info.plist", "wb") as f:
    plistlib.dump(plist, f)

out = pathlib.Path("dist") / "Aktar.alfredworkflow"
out.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for name in ["info.plist", "icon.png", "src/aktar-path.sh", "src/upload.sh", "src/history.js", "LICENSE"]:
        info = zipfile.ZipInfo(name)
        info.external_attr = (0o755 if name.startswith("src/") else 0o644) << 16
        info.compress_type = zipfile.ZIP_DEFLATED
        z.writestr(info, open(name, "rb").read())
print(out)
