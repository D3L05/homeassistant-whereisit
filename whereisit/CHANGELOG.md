# Changelog

## 0.4.43
- QR codes now contain a link that a phone camera opens in the HA Companion App, straight to the box
- Links to a box or unit open it directly instead of the home page
- Add the `qr_link_base` option to change the start of the link
- The in-app scanner reads both the old and the new labels
- Fix startup crash on new builds: SQLAlchemy 2.1 no longer installs `greenlet` by default

## 0.4.42
- Add name sorting controls for storage units, boxes, and items
- Toggle each list between ascending (A–Z) and descending (Z–A) order
- Use case-insensitive natural sorting for names such as `Box 2` and `Box 10`
- Keep sorting local to the current view without changing stored data

## 0.4.41
- Search now also matches item and box descriptions
- Add created/modified date tracking for boxes
- Fix item creation crash when no categories are provided
- Auto-include typed category text on save (no need to press Enter)

## 0.4.40
- Add Multi-Category support for items
- Add Pills (chips) UI for managing multiple categories
- Add Backup and Restore system in Settings
- Fix search result "Edit" button redirect bug
- Fix various async loading and database integrity issues

## 0.4.39
- Add Ko-fi donation button to README

## 0.4.38
- Show descriptive error messages when QR scanner camera fails

## 0.4.37
- Fix case-sensitive search for Cyrillic characters
- Search is now fully case-insensitive for all languages

## 0.4.36
- Fix circular serialization error in search results
- Items and boxes no longer cause 500 errors when both appear in results

## 0.4.35
- Add ability to move boxes between storage units
- Add ability to move items between boxes
- Show storage location when managing items
