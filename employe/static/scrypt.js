// $(document).ready(function(){
//     // activate tooltip
//     $('[data-toggle="tooltip"]').tooltip();

//     // select/deselect checkbox
//     var checkbox =$('table tbody input[type="checkbox"]');
//     $('#selectAll').click(function(){
//         if(this.checked){
//             checkbox.each(function(){
//                 thic.checked=true;
//             });

//         }else{
//             checkbox.each(function(){
//                 this.checked=false;
//             });
//         }
//     });
//     checkbox.click(function(){
//         if(!this.checked){
//             $('#selectAll').pop("checked", false)
//         }
//     });
// });





$(document).ready(function(){

$('#employeeTable').DataTable();


// SELECT ALL CHECKBOX

$("#selectAll").click(function(){

$(".rowCheck").prop('checked', $(this).prop('checked'));

toggleDeleteButton();

});


// CHECKBOX INDIVIDUEL

$(".rowCheck").click(function(){

toggleDeleteButton();

});


// AFFICHER BOUTON SUPPRIMER

function toggleDeleteButton(){

let selected = $(".rowCheck:checked").length;

if(selected > 0){

$("#deleteSelected").removeClass("d-none");

}else{

$("#deleteSelected").addClass("d-none");

}

}

});