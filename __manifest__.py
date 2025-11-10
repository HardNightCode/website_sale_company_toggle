{
    "name": "Website Sale: Toggle Empresa/NIF en checkout",
    "version": "18.0.1.6",
    "summary": "Casilla 'Facturar como empresa' que muestra/oculta Empresa y NIF",
    "category": "Website/Website",
    "license": "LGPL-3",
    "author": "Nexus SP Solutions",
    "depends": ["website_sale"],
    "data": ["views/templates.xml"],
    "assets": {
        "web.assets_frontend": [
            # El módulo ya no depende de JS de assets para funcionar
            # "website_sale_company_toggle/static/src/js/company_toggle.js",
        ],
    },
    "installable": True,
}
