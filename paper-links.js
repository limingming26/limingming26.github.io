// Paper links from the CV and research lists use the same stable fragment IDs.
function showLinkedPaper() {
    const id = window.location.hash.slice(1);
    if (!/^paper-\d+$/.test(id)) return;

    const paper = document.getElementById(id);
    if (!paper) {
        // Keep old homepage bookmarks useful after the selection changes.
        if (document.getElementById("selected-research")) {
            window.location.replace("publications.html#" + id);
        }
        return;
    }

    const summary = paper.querySelector("details.paper-summary");
    if (summary) summary.open = true;
}

showLinkedPaper();
window.addEventListener("hashchange", showLinkedPaper);
