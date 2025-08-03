// var body = document.getElementsByTagName("body")[0]
var body = document.body;

window.onclick = function(event) {
    if (event.target == body) {
        document.getElementById("id01").style.display = "none";
        $('.trash').removeClass('active_button');
    }
};
table = document.getElementsByTagName("table")
tr = document.getElementsByTagName("tr")
$('.trash').on('click', function(){       // Class of the icon !!!
    $('.trash').removeClass('active_button');
    $(this).addClass('active_button');
    cell = $(this).parent()               // The parent of icon is the cell  !!
    row = cell.parent()                   // The parent of a cell is the row !!
    row.addClass("active_row_style")
    $(this).addClass('url_address');
});
function dialog_function(){
    document.getElementById("id01").style.display = "block";
};
function close_function(){
    document.getElementById("id01").style.display = "none";
    $('.trash').removeClass('active_button');
    $('.trash').removeClass('url_address');
    $('.row_styles').removeClass('active_row_style');
};
function delete_function(){
    document.getElementById("id01").style.display = "none";
    document.getElementById("delete_box").style.display = "flex";
    setTimeout(function(){
        document.getElementById("delete_box").style.display = "none";
        $('.trash').removeClass('active_button');
        $('.trash').removeClass('url_address');
        $('.row_styles').removeClass('active_row_style');
        }, 1000);
};
function confirm_function(){
    document.getElementById("id01").style.display = "none";
    document.getElementById("confirm_box").style.display = "flex";
    setTimeout(function(){
        document.getElementById("confirm_box").style.display = "none";
        $('.trash').removeClass('active_button');
        $('.row_styles').removeClass('active_row_style');
        let url = $('.url_address').attr("data-url");   //// Here I found my url variable !!!
        document.location.href = url;     // My url was define when the button is clicked !!!
        $('.trash').removeClass('url_address');
        }, 1000);
};