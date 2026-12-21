# Obscura setup (Windows, about 5 minutes)

Obscura is the headless browser 01 Research Analyst uses for pages that need JavaScript, like the Meta Ad Library. It's connected only to this folder (`Business Team/.mcp.json`), so the Studio's bots never see it.

1. **Check the project.** Open `github.com/h4ckf0r0day/obscura/releases`. Look at the latest release date, recent commits and whether issues get answers. If it looks abandoned or anything seems off, stop.
2. **Download** `obscura-x86_64-windows.zip`, the default build. Not a file with `-stealth` in its name: the default build has no stealth mode at all.
3. **Extract** it to `C:\Tools\obscura\`, keeping the bundled DLLs next to the `.exe` files.
4. **No PATH step needed.** `.mcp.json` points at `C:\Tools\obscura\obscura.exe` directly. To check the program runs, open PowerShell and run `C:\Tools\obscura\obscura.exe --help`; a help screen means it works.
5. **First use:** open Claude Code in `Business Team` (or start the 01 bot in MausBot). Claude Code asks once whether to allow the project's `obscura` server; allow it.
6. **Test:** ask 01: "Test Obscura: open the Meta Ad Library, search active ads for [a brand you name], report the number of active ads and the oldest start date, following workflows/web-browsing.md." Check for real numbers with a link and a pause between pages.

No `--stealth` and no `--proxy`, ever. The user-agent in `.mcp.json` says honestly who is browsing; if a site refuses it, 01 writes "not readable" and you check that site by hand if it matters.
