# Configuration

Copy `config.example.yml` to the untracked `config.yml`. Unknown and missing
keys are rejected at startup.

## Telegram

`api_id`, `api_hash`, and `bot_token` authenticate the Telethon bot session.
`session_path` is the persistent MTProto session file; its parent must be
writable and survive restarts. Keep real credentials only in untracked
`config.yml`.

`progress_refresh_seconds` controls persisted progress and Telegram panel
updates; it does not delay downloads. `max_concurrent_downloads` bounds active
MTProto transfers globally; additional files remain queued.
`allowed_user_ids` contains the numeric IDs of authorized operators. Only their
private chats are accepted.

The repository example uses two active transfers and a 10-second refresh.

## TaskFlow

`taskflow.webui_url` is the HTTPS address opened by the Telegram `/taskflow`
command and by the `Apri WebUI TaskFlow` button shown after a manual
publication completes. Authentication remains inside the normal TaskFlow
WebUI login; the importer never appends the access token to the URL. The bot
opens the canonical responsive TaskFlow WebUI as a Telegram WebView. TaskFlow
retains the token in that browser's local storage after the first login.
At startup the importer also registers `Apri TaskFlow` as Telegram's permanent
bot menu button using the same URL. The `/taskflow` command remains available
as a fallback.

`taskflow.api_base_url` and `api_token` authorize the Quick Workflow branch.
`filesystem_integration_code` identifies the integration refreshed after gate
publication. Poll and timeout values bound package-ID reconciliation; the bot
matches the exact published path and byte size before creating a workflow.

## TMDB

`tmdb.api_key` belongs to this importer. The bot queries `api_base_url`
directly with the configured language and returns at most `max_results`
candidates. `episode_patterns` is configuration data used only for Quick TV
sessions to normalize tokens such as `1x10` to `S01E10` before download.

## Paths and files

`paths.staging` and `paths.gate` must be absolute, distinct, non-nested, and on
the same filesystem. TaskFlow monitors only the gate. `paths.log_file` is the
internal importer log.

`files.allowed_extensions` defines phase-one video types. Matching is case
insensitive. `minimum_free_gib` is the free-space reserve left after staging a
file. There is intentionally no 7z setting yet.

All operational paths, extensions, timeouts, user IDs, reserves, URLs, and log
levels belong in `config.yml`; source code contains no deployment values.
