let lives_left = Number(sessionStorage.getItem("lives_left") ?? 3);

let gen_num;

const checkmark_img = document.getElementById("checkmark");
const cross_mark_img = document.getElementById("cross_mark");

const overlay = document.getElementById("overlay");

const yesButton = document.getElementById("yesbutton");
const noButton = document.getElementById("nobutton");

function change_bg_color(bg_color) {
  yesButton.disabled = true;
  noButton.disabled = true;
  
  overlay.style.backgroundColor = bg_color;

  setTimeout(() => {
    overlay.style.backgroundColor = "rgba(204, 51, 51, 0)";

    cross_mark_img.style.display = "none";
    checkmark_img.style.display = "none";
  }, 3000);

  setTimeout(() => {
    window.location.href = "/game";
  }, 3500);
}

// Fetching gen_num from gen_email.py
async function fetch_number() {
  const response = await fetch("https://frozen-peaks-4a15.onrender.com/number");

  if (!response.ok) {
    throw new Error(`HTTP error: ${response.status}`);
  }

  const number = Number(await response.text());

  if (![0, 1].includes(number)) {
    throw new Error("Invalid number received");
  }

  gen_num = number;
}

// Checking the answer if the user clicked yes
function process_answer(number) {
  if (gen_num === number) {
    console.log("correct!");

    checkmark_img.style.display = "block";

    change_bg_color("rgba(51, 153, 51, 0.3)");
    
  } else {
    console.log("incorrect");
    
    cross_mark_img.style.display = "block";

    // Really confusing stuff about life counts /jk
    lives_left -= 1;

    if (lives_left === 0) {
      sessionStorage.setItem("lives_left_isZero", true);
    } else {
      sessionStorage.setItem("lives_left", lives_left);
    }
    
    change_bg_color("rgba(255, 51, 51, 0.3)");
  }
}


yesButton.addEventListener("click", async () => {
  yesButton.disabled = true;
  noButton.disabled = true;
  
  console.log("Yes EventListener triggered!");

  try {
    await fetch_number();
    process_answer(1);
    
  } catch (err) {
    console.error("Failed to fetch number:", err);
    
    yesButton.disabled = false;
    noButton.disabled = false;
  }
});

// Checking the answer if the user clicked no
noButton.addEventListener("click", async () => {
  yesButton.disabled = true;
  noButton.disabled = true;
  
  console.log("No EventListener triggered!");

  try {
    await fetch_number();
    process_answer(0);
    
  } catch (err) {
    console.error("Failed to fetch number:", err);
    
    yesButton.disabled = false;
    noButton.disabled = false;
  }
});


async function loadEmail() {
  try {
    const response_str = await fetch("https://frozen-peaks-4a15.onrender.com/text");
    
    // Stops the program and throws an error if the server responds with any non success code
    if (!response_str.ok) throw new Error(`HTTP error: ${response_str.status}`);

    console.log("Successfully fetched string");

    console.log(response_str);
    
    const response = await response_str.json();

    console.log("String has been parsed")

    let text;

    if (Array.isArray(response)) {
      // Combine the strings in response, an array, into one block of text, separated by line breaks
      text = response.join("\n");
    } else {
      // If response is already a single value (ex. "Hi there", use it directly)
      text = response;
    }

    yesButton.disabled = false;
    noButton.disabled = false;
    
    console.log(text);
    
    // Updating the DOM
    document.getElementById("output").textContent = text;
  } catch (err) {
    console.error("Failed to load email:", err);
    document.getElementById("output").textContent = "Could not load content.";
  }
}

loadEmail();
