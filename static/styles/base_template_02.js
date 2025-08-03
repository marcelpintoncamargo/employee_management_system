var mini_01 = true;

function toggle_container(){
    if (mini_01){
        document.getElementsByClassName("container")[0].style.marginTop = "0px"
        document.getElementById("icon_toolbar_up").style.display = "flex"
        document.getElementById("icon_toolbar_down").style.display = "none"
        this.mini_01 = false;
    }
    else{
        document.getElementsByClassName("container")[0].style.marginTop = "-120px"
        document.getElementById("icon_toolbar_up").style.display = "none"
        document.getElementById("icon_toolbar_down").style.display = "flex"
        this.mini_01 = true;
    }
}