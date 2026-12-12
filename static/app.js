const today = document.getElementById("today");
if (today) {
  today.textContent = new Intl.DateTimeFormat("en", {
    weekday: "long", month: "long", day: "numeric"
  }).format(new Date());
}

const dialog = document.getElementById("editDialog");
const editForm = document.getElementById("editForm");

document.querySelectorAll(".edit-trigger").forEach(button => {
  button.addEventListener("click", () => {
    const d = button.dataset;
    editForm.action = `/edit/${d.id}`;
    document.getElementById("editTitle").value = d.title;
    document.getElementById("editNotes").value = d.notes;
    document.getElementById("editCategory").value = d.category;
    document.getElementById("editPriority").value = d.priority;
    document.getElementById("editDue").value = d.due;
    dialog.showModal();
  });
});

document.getElementById("closeDialog").addEventListener("click", () => dialog.close());
dialog.addEventListener("click", event => {
  if (event.target === dialog) dialog.close();
});
