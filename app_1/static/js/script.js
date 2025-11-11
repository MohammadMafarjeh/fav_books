function validate_form_add(event) {
    var input_title_DOM = document.getElementById("title");
    var input_title = input_title_DOM.value;
    var result = false;
    if (input_title.length == 0) {
        input_title_DOM.style.background = "pink";
        alert("Empty Title !")

    }
    else {
        $.ajax({
            url: '/shows/' + input_title + '/check_title_existence',
            type: "GET",
            async: false,
            // timeout: 30000,
            dataType: "json",
            success: function (data) {
                // console.log("Data received:", data);
                if (data.title_exists == 1) {
                    // myForm.submit();
                    result = false;
                    alert("Existing Title , try a new title ")
                    // console.log(result + " result , inside if data.title_exists == 1 ")
                    input_title_DOM.style.background = "pink";
                }
                else {
                    result = true;
                    // console.log(result + " result , inside else ")
                    input_title_DOM.style.background = "white";
                }
            },
            error: function (xhr, status, error) {
                console.error("AJAX error:", status, error);
            },
            complete: function () {
                // console.log("AJAX request complete.");
                // console.log(result + " result , AJAX complete")
            }
        });
    }
    // console.log(result + " result , outside ajax")
    // console.log("_________________________________________")
    return result;
}

function validate_form_edit(event) {
    var input_title_DOM = document.getElementById("title");
    var input_title = input_title_DOM.value;
    var input_id_DOM = document.getElementById("hidden_input_id");
    var input_id = input_id_DOM.value;
    // console.log("id of tv-show:"+input_id);
    var result = false;
    $.ajax({
        url: '/shows/' + input_title + '/check_title_existence_edit_meth/' + input_id,
        type: "GET",
        async: false,
        // timeout: 30000,
        dataType: "json",
        success: function (data) {
            // console.log("Data received:", data);
            if (data.title_exists == '1') {
                // myForm.submit();
                result = false;
                alert("Existing Title , try a new title ");
                // console.log(result + " result , inside if data.title_exists == 1 ");
                input_title_DOM.style.background = "pink";
            }
            else {
                result = true;
                // console.log(result + " result , inside else ");
                input_title_DOM.style.background = "white";
            }
        },
        error: function (xhr, status, error) {
            console.error("AJAX error:", status, error);
        },
        complete: function () {
            // console.log("AJAX request complete.");
            // console.log(result + " result , AJAX complete");
        }
    });
    // console.log(result + " result , outside ajax")
    // console.log("_________________________________________");
    return result;
}
