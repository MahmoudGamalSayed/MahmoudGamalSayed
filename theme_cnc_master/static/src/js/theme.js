odoo.define("theme_cnc_master.theme", function (require) {
    "use strict";

    const publicWidget = require("web.public.widget");

    publicWidget.registry.CncMasterTheme = publicWidget.Widget.extend({
        selector: ".cm-hero",
        start() {
            return this._super(...arguments);
        },
    });
});
