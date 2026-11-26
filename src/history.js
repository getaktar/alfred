#!/usr/bin/osascript -l JavaScript
// Alfred Script Filter: "Upload Clipboard" first, then the recent uploads
// that match the query (aktar history --json). Enter copies the link,
// Cmd-Enter opens it.
ObjC.import("stdlib");

function shell(command) {
  const app = Application.currentApplication();
  app.includeStandardAdditions = true;
  return app.doShellScript(command);
}

function quote(text) {
  return "'" + String(text).replace(/'/g, "'\\''") + "'";
}

function run(argv) {
  const query = (argv[0] || "").trim();
  const items = [];
  if (!query) {
    items.push({
      uid: "aktar-clipboard",
      title: "Upload Clipboard",
      subtitle: "Upload the file, image or text on the clipboard and copy its link",
      arg: "::clipboard",
      icon: { path: "icon.png" },
    });
  }
  let uploads = [];
  let problem = null;
  try {
    // Alfred runs scripts in the workflow's folder; zsh for the helper's syntax.
    const command = "source src/aktar-path.sh && bin=$(aktar_bin) || { print AKTAR_ERROR:missing; exit 0 }; PATH=\"${bin:h}:/opt/homebrew/bin:/usr/local/bin:$PATH\" \"$bin\" history --json --limit 30 " + (query ? quote(query) : "") + " 2>/dev/null || print AKTAR_ERROR:run";
    const json = shell("/bin/zsh -c " + quote(command));
    if (json.indexOf("AKTAR_ERROR:missing") !== -1) problem = { title: "Install the aktar command", subtitle: "brew install getaktar/tap/aktar-cli, then aktar login", url: "https://getaktar.com/cli/" };
    else if (json.indexOf("AKTAR_ERROR:run") !== -1) problem = { title: "Can't reach Aktar", subtitle: "Open Aktar and turn on Settings > Integrations > Allow local connections, then run aktar login", url: "https://getaktar.com/cli/" };
    else uploads = JSON.parse(json);
  } catch (error) {
    problem = { title: "Can't list uploads", subtitle: String(error), url: "https://getaktar.com/cli/" };
  }
  if (problem) {
    items.push({ title: problem.title, subtitle: problem.subtitle, valid: false, icon: { path: "icon.png" }, mods: { cmd: { arg: problem.url, valid: true, subtitle: "Open the setup page" } } });
  }
  for (const upload of uploads) {
    const link = upload.shortUrl || upload.url;
    items.push({
      uid: upload.id,
      title: upload.filename,
      subtitle: upload.createdAt.slice(0, 10) + " · " + upload.destinationName + " · " + link,
      arg: link,
      quicklookurl: upload.url,
      text: { copy: link, largetype: link },
      mods: { cmd: { arg: upload.url, subtitle: "Open " + upload.url } },
    });
  }
  if (query && uploads.length === 0 && !problem) items.push({ title: "No uploads match “" + query + "”", valid: false, icon: { path: "icon.png" } });
  return JSON.stringify({ items: items });
}
