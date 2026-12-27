# Myth Studio 4

Make a Greek mythology comic in your browser. Choose a scene, pose characters and creatures, and tell the story using speech bubbles, thoughts and captions. The editor includes 362 images, 66 scenes and nine panel layouts.

## Get started

1. Choose **Code → Download ZIP** on GitHub and extract the archive.
2. Keep the **art** folder beside **index.html**. Open **index.html** in a modern browser. No account, installation or internet connection is needed to use the editor.
3. Edit *The Island Adventure* or choose **New → Blank page**. Give the comic a title and choose a template.

## Try a four-panel story

| Panel | Story prompt | Tool to try |
| --- | --- | --- |
| 1 | Where has the hero arrived? | Select a panel, then choose a scene. |
| 2 | Who stands in the way? | Add two characters. Use **Flip** to make them face one another. |
| 3 | What does the hero decide? | Copy the panel, change a pose and add a thought bubble. |
| 4 | What changes because of that choice? | Add a new scene and a caption showing the consequence. |

Drag an item to move it. Drag a corner to resize it. Use **Layers** to select something hidden behind another item. Double-click text to edit it. Use **Add page** to continue the story.

## Save and share

- **Save** downloads an editable `.myth.json` file. Save before closing the tab.
- **Open** loads that file so you can continue editing.
- **Export** lets you create a picture or print the book. Keep the editable project as well.

This repository is public. Keep student work and identifying details out of GitHub. The included Git ignore rules exclude local project saves by default.

## Hosting and single-file use

For a static website, copy `index.html` and the entire `art/` directory together. The browser loads all nine artwork files at startup.

To recreate the original self-contained HTML for offline distribution, run the following from the extracted project directory with Python 3 installed.

```sh
python3 standalone.py
```

The generated `MythStudio.html` includes the artwork and runs on its own. Python is only needed to build this edition. The original import was checked by comparing the rebuilt file byte for byte with the original HTML.
