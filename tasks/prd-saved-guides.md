# Bridge | Saved Guides

**Version 1 · Draft for review · Student workspace**

## Overview and goals

Changing the target role in My Learning changes the roadmap on screen. Students need a way to return to a useful resource or an entire roadmap without recreating the original match. A saved item should survive a reload and be reachable in one navigation step from the student workspace.

## User stories

- As a student comparing roles, I want to keep a complete roadmap while I explore another role.
- As a student studying one skill, I want to save a single resource, find it by skill and track completion from either page.

## Functional requirements

1. In My Learning, offer **Save roadmap** beside the selected target and **Save resource** beside each link. Show a visible saved state and allow removal from either page.
2. Add **Saved Guides** to student navigation. Show title, type, relevant skills, folder and progress. Open a resource at its original URL or reopen a saved roadmap inside Bridge.
3. Save the complete displayed roadmap, including its target, skill gaps, steps and resource links. Keep it available when recommendations change. Saving a roadmap does not separately bookmark its links.
4. Support creating, renaming and deleting folders. Each item belongs to one folder or remains unfiled. Deleting a folder moves its items to Unfiled.
5. Search titles and skills without regard to case. Combine search with folder, item type and completion filters. Provide a clear-filters action and distinct messages for an empty library and zero matches.
6. Reuse My Learning's self-reported resource completion. Show completed links out of total on each roadmap. A roadmap with no links shows “No resources to track.” Removing a bookmark preserves completion history.

## Design and storage

Match both existing themes. Store bookmarks and folders in browser local storage, separated by signed-in student ID. Explain that clearing site data removes local saves. If storage fails, show an error and leave the previous state intact. Keep existing server-backed completion records separate.

## Acceptance criteria and success measure

Release when all five scenarios pass in both themes.

- Save a guide and reload. It still shows as saved, with exactly one library entry.
- Change the target role. The saved roadmap still opens with the original steps and links.
- Find a saved resource using search and combined filters. Delete its folder and find it under Unfiled.
- Mark a link complete, check both views, then unsave it. Completion remains recorded.
- Switch students in the same browser. The second student sees none of the first student's saves. Switch back and confirm they reappear.

## Non-goals and open question

Defer bookmark synchronization across devices, sharing and offline copies of external content. Keep assessment scoring, matching and certificate verification unchanged.

For future account sync, should students choose which local bookmarks to import or merge all automatically?
