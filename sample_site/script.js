document.addEventListener("DOMContentLoaded", function() {
    document.getElementById("dynamic-content").innerHTML =
        "<p>This content was loaded dynamically using JavaScript.</p>";

    let jsContent = document.getElementById("js-content");
    if (jsContent) {
        jsContent.innerHTML =
            "<p>This article section was injected via JavaScript.</p>";
    }

    let dynamicSection = document.getElementById("dynamic-section");
    if (dynamicSection) {
        dynamicSection.innerHTML =
            "<p>More dynamic content rendered by JS.</p>";
    }
});