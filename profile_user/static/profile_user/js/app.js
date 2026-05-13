const editBtn = document.getElementById("editBtn");
const cancelBtn = document.getElementById("cancelBtn");
const actions = document.getElementById("actions");

const inputs = [
    document.getElementById("first_name"),
    document.getElementById("last_name"),
    document.getElementById("middle_name")
].filter(Boolean);

let oldValues = {};

editBtn.onclick = () => {
    inputs.forEach(input => {
        oldValues[input.id] = input.value;
        input.readOnly = false;
    });

    actions.style.display = "block";
    editBtn.style.display = "none";
};

cancelBtn.onclick = () => {
    inputs.forEach(input => {
        input.value = oldValues[input.id];
        input.readOnly = true;
    });

    actions.style.display = "none";
    editBtn.style.display = "block";
};