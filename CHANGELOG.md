# Changelog

## 1.0.0-rc.5

- Compare referral URLs with the actual recorded destinations before treating two links as pointing to the same page.
- Show the number of parameter filters, Page availability and response completeness in the shared OpenLinx queries.
- Explain how to replace a manual installation without retaining files from older versions.

## 1.0.0-rc.4

- Ship the instructions, examples and agent prompts in English. Use the repository or a versioned download to install the skill.

## 1.0.0-rc.3

- Keep local paths and decoding errors out of report diagnostics. Preserve the row number for malformed records.

## 1.0.0-rc.2

### Changed

- Check raw redirects against resolved destinations. Keep all disjoint response files in one observation, reject duplicate keys and preserve loop and fetch states. The offline calculator ships with its local HTTP helper.
- Choose search engines from the requested market and page language independently of the conversation language.

## 1.0.0-rc.1

### Added

- Verify placements, paths and intended actions independently after a move.
- Separate a publisher-side loss from failures on a tracker or a receiving site.
- Compare anchor frequencies by row and by host, review paid and user-generated links and assess requests to disavow links.
- Check CSV or TSV reports against optional local JSON responses with a Python calculator.
- Try synthetic examples, including a broken jump after a permanent move.
