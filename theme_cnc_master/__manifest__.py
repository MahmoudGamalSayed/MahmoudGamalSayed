{
    "name": "CNC Master Theme",
    "summary": "Website theme for CNC Master",
    "version": "1.0.0",
    "category": "Theme/Corporate",
    "website": "https://cncmaster1.odoo.com",
    "author": "CNC Master",
    "license": "LGPL-3",
    "depends": ["website"],
    "data": [
        "views/assets.xml",
        "views/pages/home.xml",
    ],
    "assets": {
        "web.assets_frontend": [
            "theme_cnc_master/static/src/scss/theme.scss",
            "theme_cnc_master/static/src/js/theme.js",
        ],
    },
    "application": False,
    "installable": True,
}
