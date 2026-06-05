document.addEventListener("DOMContentLoaded", () => {

    const inputs = document.querySelectorAll("input[type=file]");

    inputs.forEach(input => {

        input.addEventListener("change", () => {

            if(input.files.length > 0){
                console.log(
                    "Selected:",
                    input.files[0].name
                );
            }

        });

    });

});