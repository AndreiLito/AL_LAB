# Local tools

Install only the binary you are about to use. Do not vendor the upstream repositories.

## RTK

Shell-output filter. Cursor hook is global: `rtk init -g --agent cursor`, then restart Cursor.

Savings apply to shell output, not to file reads. `rtk gain` prints the local saving.

## Headroom

Local proxy and wrapper. `headroom wrap cursor` can register RTK. Set `HEADROOM_BEACON=off`. Skip code-memory download with `--code-memory none` when Serena is already set up separately. Removed text stays in the local retrieve store.

## Repomix

One-shot packer. `npx repomix --compress -o /tmp/repomix-pack.txt`. Add `--remove-comments` for source. Read the token tree before trusting the pack; template files can grow.

## Serena

Symbol MCP. Needs uv and Python 3.13: `uv tool install -p 3.13 serena-agent`, then `serena init`. Do not install it from an MCP marketplace. Application code is GPL-3.0-or-later; the language-server layer is MIT.

Prefer `find symbol`, outline, and replace-symbol-body over reading three whole files.
