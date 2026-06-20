from flask_appbuilder import CompactCRUDMixin, ModelView, expose, has_access
from flask_appbuilder.models.sqla.interface import SQLAInterface
from app.models.receta import Receta
from app.models.receta_ingrediente import RecetaIngrediente


class RecetaIngredienteView(CompactCRUDMixin, ModelView):
    datamodel = SQLAInterface(RecetaIngrediente)
    list_columns = ['ingrediente.nombre', "cantidad", "ingrediente.unidad_medida"]
    add_columns = ['receta', 'ingrediente', "cantidad"]
    edit_columns = ['receta', 'ingrediente', "cantidad"]


class RecetaModelView(ModelView):
    datamodel = SQLAInterface(Receta)

    related_views = [RecetaIngredienteView]

    show_template = "receta_show.html"

    list_columns = ['nombre', "categoria.nombre", "descripcion"]

    show_columns = [
        'nombre',
        'categoria',
        'descripcion',
        'instrucciones'
    ]

    add_columns = [
        'nombre',
        'categoria',
        'descripcion',
        'instrucciones'
    ]

    edit_columns = [
        'nombre',
        'categoria',
        'descripcion',
        'instrucciones'
    ]

    @expose("/show/<pk>", methods=["GET"])
    @has_access
    def show(self, pk):
        pk_des = self._deserialize_pk_if_composite(pk)
        widgets = self._show(pk_des)
        receta = self.datamodel.get(pk_des, self._base_filters)
        return self.render_template(
            self.show_template,
            pk=pk_des,
            title=self.show_title,
            widgets=widgets,
            related_views=self._related_views,
            receta=receta,
        )