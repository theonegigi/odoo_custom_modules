{
    "name":"School Management System",
    "version":"1.0",
    "category":"school",
    "summary":"Manage Student Information and auto-generate student codes",
    "depends":["base"],
    "data":[
        "security/ir.model.access.csv",
        "views/school_student_views.xml",
        "views/school_student_menus.xml"
    ],
    "installable":True,
    "application":True,
    "license":"LGPL-3",
}