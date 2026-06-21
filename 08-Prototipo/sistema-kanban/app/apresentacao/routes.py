from flask import flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required, login_user, logout_user

from app.apresentacao import apresentacao_bp
from app.servicos.acesso import (
    ErroAcesso,
    autenticar_usuario,
    cadastrar_usuario,
    listar_projetos_participantes,
)
from app.servicos.configuracao_quadro import (
    ErroConfiguracaoQuadro,
    consultar_configuracao,
    criar_raia,
    definir_limites_wip,
    editar_raia,
    excluir_raia,
    obter_raia,
)
from app.servicos.cartoes import (
    ErroCartao,
    criar_cartao,
    editar_cartao,
    excluir_cartao,
    mover_cartao,
    obter_cartao,
    preparar_edicao_cartao,
    preparar_movimentacao_cartao,
    preparar_novo_cartao,
)
from app.servicos.quadros import (
    ErroQuadro,
    consultar_quadro,
    criar_quadro,
    editar_quadro,
    excluir_quadro,
    listar_quadros,
    obter_quadro,
)
from app.servicos.metricas import consultar_metricas, periodo_padrao


@apresentacao_bp.get("/")
def inicio():
    if current_user.is_authenticated:
        return redirect(url_for("apresentacao.projetos"))
    return redirect(url_for("apresentacao.login"))


@apresentacao_bp.route("/cadastro", methods=["GET", "POST"])
def cadastro():
    if current_user.is_authenticated:
        return redirect(url_for("apresentacao.projetos"))

    erros = {}
    if request.method == "POST":
        try:
            erros = cadastrar_usuario(
                request.form.get("nome", ""),
                request.form.get("email", ""),
                request.form.get("senha", ""),
                request.form.get("confirmacao", ""),
            )
        except ErroAcesso as erro:
            flash(str(erro), "erro")
        else:
            if not erros:
                flash("Conta criada com sucesso. Faca login para continuar.", "sucesso")
                return redirect(url_for("apresentacao.login"))
            flash("Revise os campos indicados.", "erro")

    return render_template("cadastro.html", erros=erros)


@apresentacao_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("apresentacao.projetos"))

    if request.method == "POST":
        usuario = autenticar_usuario(
            request.form.get("email", ""),
            request.form.get("senha", ""),
        )
        if usuario is not None:
            login_user(usuario)
            flash("Login realizado com sucesso.", "sucesso")
            return redirect(url_for("apresentacao.projetos"))
        flash("E-mail ou senha invalidos.", "erro")

    return render_template("login.html")


@apresentacao_bp.post("/logout")
@login_required
def logout():
    logout_user()
    flash("Sessao encerrada com sucesso.", "sucesso")
    return redirect(url_for("apresentacao.login"))


@apresentacao_bp.get("/projetos")
@login_required
def projetos():
    projetos_acessiveis = listar_projetos_participantes(current_user.id)
    return render_template("projetos.html", projetos=projetos_acessiveis)


@apresentacao_bp.get("/projetos/<int:projeto_id>/quadros")
@login_required
def quadros(projeto_id):
    try:
        projeto, quadros_do_projeto = listar_quadros(current_user.id, projeto_id)
    except ErroAcesso as erro:
        flash(str(erro), "erro")
        return redirect(url_for("apresentacao.projetos"))
    return render_template(
        "quadros.html",
        projeto=projeto,
        quadros=quadros_do_projeto,
    )


@apresentacao_bp.route("/projetos/<int:projeto_id>/quadros/novo", methods=["GET", "POST"])
@login_required
def novo_quadro(projeto_id):
    try:
        projeto, _ = listar_quadros(current_user.id, projeto_id)
        erros = {}
        if request.method == "POST":
            quadro, erros = criar_quadro(
                current_user.id,
                projeto_id,
                request.form.get("nome", ""),
                request.form.get("descricao", ""),
            )
            if not erros:
                flash("Quadro criado com sucesso.", "sucesso")
                return redirect(url_for("apresentacao.quadro", quadro_id=quadro.id))
            flash("Revise os campos indicados.", "erro")
    except (ErroAcesso, ErroQuadro) as erro:
        flash(str(erro), "erro")
        return redirect(url_for("apresentacao.projetos"))

    return render_template("quadro_formulario.html", projeto=projeto, erros=erros)


@apresentacao_bp.get("/quadros/<int:quadro_id>")
@login_required
def quadro(quadro_id):
    try:
        quadro_atual, raias, colunas, cartoes = consultar_quadro(
            current_user.id, quadro_id
        )
    except ErroAcesso as erro:
        flash(str(erro), "erro")
        return redirect(url_for("apresentacao.projetos"))
    return render_template(
        "quadro_detalhes.html",
        quadro=quadro_atual,
        raias=raias,
        colunas=colunas,
        cartoes=cartoes,
    )


@apresentacao_bp.get("/quadros/<int:quadro_id>/metricas")
@login_required
def metricas_quadro(quadro_id):
    data_inicial_padrao, data_final_padrao = periodo_padrao()
    data_inicial = request.args.get("data_inicial", data_inicial_padrao)
    data_final = request.args.get("data_final", data_final_padrao)
    try:
        quadro_atual, resultado, erros = consultar_metricas(
            current_user.id, quadro_id, data_inicial, data_final
        )
    except ErroAcesso as erro:
        flash(str(erro), "erro")
        return redirect(url_for("apresentacao.projetos"))
    if erros:
        flash("Revise o periodo informado.", "erro")
    return render_template(
        "metricas_quadro.html",
        quadro=quadro_atual,
        metricas=resultado,
        erros=erros,
        data_inicial=data_inicial,
        data_final=data_final,
    )


@apresentacao_bp.route(
    "/quadros/<int:quadro_id>/raias/<int:raia_id>/colunas/<int:coluna_id>/cartoes/novo",
    methods=["GET", "POST"],
)
@login_required
def novo_cartao(quadro_id, raia_id, coluna_id):
    try:
        quadro_atual, raia, coluna, participantes = preparar_novo_cartao(
            current_user.id, quadro_id, raia_id, coluna_id
        )
        erros = {}
        if request.method == "POST":
            cartao, erros = criar_cartao(
                current_user.id,
                quadro_id,
                raia_id,
                coluna_id,
                request.form,
            )
            if not erros:
                flash("Cartao criado com sucesso.", "sucesso")
                return redirect(
                    url_for(
                        "apresentacao.consultar_cartao",
                        quadro_id=quadro_id,
                        cartao_id=cartao.id,
                    )
                )
            flash("Revise os campos indicados.", "erro")
    except (ErroAcesso, ErroCartao) as erro:
        flash(str(erro), "erro")
        return redirect(url_for("apresentacao.projetos"))
    return render_template(
        "cartao_formulario.html",
        quadro=quadro_atual,
        raia=raia,
        coluna=coluna,
        participantes=participantes,
        erros=erros,
    )


@apresentacao_bp.get("/quadros/<int:quadro_id>/cartoes/<int:cartao_id>")
@login_required
def consultar_cartao(quadro_id, cartao_id):
    try:
        quadro_atual, resultado, raias, colunas = preparar_movimentacao_cartao(
            current_user.id, quadro_id, cartao_id
        )
    except (ErroAcesso, ErroCartao) as erro:
        flash(str(erro), "erro")
        return redirect(url_for("apresentacao.projetos"))
    cartao, responsavel, raia, coluna = resultado
    return render_template(
        "cartao_detalhes.html",
        quadro=quadro_atual,
        cartao=cartao,
        responsavel=responsavel,
        raia=raia,
        coluna=coluna,
        raias=raias,
        colunas=colunas,
        erros_movimentacao={},
    )


@apresentacao_bp.post(
    "/quadros/<int:quadro_id>/cartoes/<int:cartao_id>/mover"
)
@login_required
def mover_cartao_rota(quadro_id, cartao_id):
    try:
        cartao, erros, aviso_wip = mover_cartao(
            current_user.id, quadro_id, cartao_id, request.form
        )
        if not erros:
            flash("Cartao movido com sucesso.", "sucesso")
            if aviso_wip:
                flash(aviso_wip, "aviso")
            return redirect(url_for("apresentacao.quadro", quadro_id=quadro_id))

        if request.headers.get("X-Movimentacao-Arraste") == "1":
            flash(next(iter(erros.values())), "erro")
            return redirect(url_for("apresentacao.quadro", quadro_id=quadro_id))

        quadro_atual, resultado, raias, colunas = preparar_movimentacao_cartao(
            current_user.id, quadro_id, cartao_id
        )
        cartao, responsavel, raia, coluna = resultado
        flash("Revise o destino indicado.", "erro")
        return render_template(
            "cartao_detalhes.html",
            quadro=quadro_atual,
            cartao=cartao,
            responsavel=responsavel,
            raia=raia,
            coluna=coluna,
            raias=raias,
            colunas=colunas,
            erros_movimentacao=erros,
        )
    except (ErroAcesso, ErroCartao) as erro:
        flash(str(erro), "erro")
        return redirect(url_for("apresentacao.projetos"))


@apresentacao_bp.route(
    "/quadros/<int:quadro_id>/cartoes/<int:cartao_id>/editar",
    methods=["GET", "POST"],
)
@login_required
def editar_cartao_rota(quadro_id, cartao_id):
    try:
        quadro_atual, resultado, participantes = preparar_edicao_cartao(
            current_user.id, quadro_id, cartao_id
        )
        cartao, _, raia, coluna = resultado
        erros = {}
        if request.method == "POST":
            cartao, erros = editar_cartao(
                current_user.id, quadro_id, cartao_id, request.form
            )
            if not erros:
                flash("Cartao atualizado com sucesso.", "sucesso")
                return redirect(
                    url_for(
                        "apresentacao.consultar_cartao",
                        quadro_id=quadro_id,
                        cartao_id=cartao.id,
                    )
                )
            flash("Revise os campos indicados.", "erro")
    except (ErroAcesso, ErroCartao) as erro:
        flash(str(erro), "erro")
        return redirect(url_for("apresentacao.projetos"))
    return render_template(
        "cartao_formulario.html",
        quadro=quadro_atual,
        cartao=cartao,
        raia=raia,
        coluna=coluna,
        participantes=participantes,
        erros=erros,
    )


@apresentacao_bp.route(
    "/quadros/<int:quadro_id>/cartoes/<int:cartao_id>/excluir",
    methods=["GET", "POST"],
)
@login_required
def excluir_cartao_rota(quadro_id, cartao_id):
    try:
        quadro_atual, resultado = obter_cartao(current_user.id, quadro_id, cartao_id)
        cartao = resultado[0]
        if request.method == "POST":
            excluir_cartao(current_user.id, quadro_id, cartao_id)
            flash("Cartao excluido com sucesso.", "sucesso")
            return redirect(url_for("apresentacao.quadro", quadro_id=quadro_id))
    except (ErroAcesso, ErroCartao) as erro:
        flash(str(erro), "erro")
        return redirect(url_for("apresentacao.projetos"))
    return render_template(
        "cartao_excluir.html", quadro=quadro_atual, cartao=cartao
    )


@apresentacao_bp.get("/quadros/<int:quadro_id>/configuracoes")
@login_required
def configuracoes_quadro(quadro_id):
    try:
        quadro_atual, raias, colunas = consultar_configuracao(current_user.id, quadro_id)
    except (ErroAcesso, ErroConfiguracaoQuadro) as erro:
        flash(str(erro), "erro")
        return redirect(url_for("apresentacao.projetos"))
    return render_template(
        "configuracoes_quadro.html",
        quadro=quadro_atual,
        raias=raias,
        colunas=colunas,
        erros={},
    )


@apresentacao_bp.route("/quadros/<int:quadro_id>/raias/nova", methods=["GET", "POST"])
@login_required
def nova_raia(quadro_id):
    try:
        quadro_atual = obter_quadro(current_user.id, quadro_id)
        erros = {}
        if request.method == "POST":
            raia, erros = criar_raia(
                current_user.id,
                quadro_id,
                request.form.get("nome", ""),
            )
            if not erros:
                flash("Raia criada com sucesso.", "sucesso")
                return redirect(
                    url_for("apresentacao.configuracoes_quadro", quadro_id=quadro_id)
                )
            flash("Revise os campos indicados.", "erro")
    except (ErroAcesso, ErroConfiguracaoQuadro) as erro:
        flash(str(erro), "erro")
        return redirect(url_for("apresentacao.projetos"))
    return render_template("raia_formulario.html", quadro=quadro_atual, erros=erros)


@apresentacao_bp.route(
    "/quadros/<int:quadro_id>/raias/<int:raia_id>/editar",
    methods=["GET", "POST"],
)
@login_required
def editar_raia_rota(quadro_id, raia_id):
    try:
        quadro_atual, raia = obter_raia(current_user.id, quadro_id, raia_id)
        erros = {}
        if request.method == "POST":
            raia, erros = editar_raia(
                current_user.id, quadro_id, raia_id, request.form.get("nome", "")
            )
            if not erros:
                flash("Raia atualizada com sucesso.", "sucesso")
                return redirect(
                    url_for("apresentacao.configuracoes_quadro", quadro_id=quadro_id)
                )
            flash("Revise os campos indicados.", "erro")
    except (ErroAcesso, ErroConfiguracaoQuadro) as erro:
        flash(str(erro), "erro")
        return redirect(url_for("apresentacao.projetos"))
    return render_template(
        "raia_formulario.html", quadro=quadro_atual, raia=raia, erros=erros
    )


@apresentacao_bp.route(
    "/quadros/<int:quadro_id>/raias/<int:raia_id>/excluir",
    methods=["GET", "POST"],
)
@login_required
def excluir_raia_rota(quadro_id, raia_id):
    try:
        quadro_atual, raia = obter_raia(current_user.id, quadro_id, raia_id)
        if request.method == "POST":
            excluir_raia(current_user.id, quadro_id, raia_id)
            flash("Raia excluida com sucesso.", "sucesso")
            return redirect(
                url_for("apresentacao.configuracoes_quadro", quadro_id=quadro_id)
            )
    except (ErroAcesso, ErroConfiguracaoQuadro) as erro:
        flash(str(erro), "erro")
        return redirect(url_for("apresentacao.projetos"))
    return render_template("raia_excluir.html", quadro=quadro_atual, raia=raia)


@apresentacao_bp.post("/quadros/<int:quadro_id>/limites-wip")
@login_required
def limites_wip(quadro_id):
    try:
        quadro_atual, raias, _ = consultar_configuracao(current_user.id, quadro_id)
        colunas, erros = definir_limites_wip(current_user.id, quadro_id, request.form)
        if not erros:
            flash("Limites WIP atualizados com sucesso.", "sucesso")
            return redirect(url_for("apresentacao.quadro", quadro_id=quadro_id))
        flash("Revise os campos indicados.", "erro")
        return render_template(
            "configuracoes_quadro.html",
            quadro=quadro_atual,
            raias=raias,
            colunas=colunas,
            erros=erros,
        )
    except (ErroAcesso, ErroConfiguracaoQuadro) as erro:
        flash(str(erro), "erro")
        return redirect(url_for("apresentacao.projetos"))


@apresentacao_bp.route("/quadros/<int:quadro_id>/editar", methods=["GET", "POST"])
@login_required
def editar_quadro_rota(quadro_id):
    try:
        quadro_atual = obter_quadro(current_user.id, quadro_id)
        erros = {}
        if request.method == "POST":
            quadro_atual, erros = editar_quadro(
                current_user.id,
                quadro_id,
                request.form.get("nome", ""),
                request.form.get("descricao", ""),
            )
            if not erros:
                flash("Quadro atualizado com sucesso.", "sucesso")
                return redirect(url_for("apresentacao.quadro", quadro_id=quadro_atual.id))
            flash("Revise os campos indicados.", "erro")
    except (ErroAcesso, ErroQuadro) as erro:
        flash(str(erro), "erro")
        return redirect(url_for("apresentacao.projetos"))

    return render_template(
        "quadro_formulario.html",
        projeto=None,
        quadro=quadro_atual,
        erros=erros,
    )


@apresentacao_bp.route("/quadros/<int:quadro_id>/excluir", methods=["GET", "POST"])
@login_required
def excluir_quadro_rota(quadro_id):
    try:
        quadro_atual = obter_quadro(current_user.id, quadro_id)
        if request.method == "POST":
            projeto_id = excluir_quadro(current_user.id, quadro_id)
            flash("Quadro excluido com sucesso.", "sucesso")
            return redirect(url_for("apresentacao.quadros", projeto_id=projeto_id))
    except (ErroAcesso, ErroQuadro) as erro:
        flash(str(erro), "erro")
        return redirect(url_for("apresentacao.projetos"))

    return render_template("quadro_excluir.html", quadro=quadro_atual)
