from datetime import date, datetime, time, timedelta, timezone

from app.repositorios import metricas as repositorio
from app.servicos.quadros import obter_quadro


SEM_DADOS = "Sem dados suficientes"


def consultar_metricas(usuario_id, quadro_id, data_inicial, data_final):
    quadro = obter_quadro(usuario_id, quadro_id)
    periodo, erros = _validar_periodo(data_inicial, data_final)
    if erros:
        return quadro, None, erros

    inicio = datetime.combine(periodo[0], time.min, tzinfo=timezone.utc)
    fim_exclusivo = datetime.combine(
        periodo[1] + timedelta(days=1), time.min, tzinfo=timezone.utc
    )
    inicio_texto = inicio.strftime("%Y-%m-%d %H:%M:%S")
    fim_texto = fim_exclusivo.strftime("%Y-%m-%d %H:%M:%S")
    registros = repositorio.listar_tempos_concluidos(
        quadro.id, inicio_texto, fim_texto
    )

    tempos = []
    for cartao, entrada_fazendo, entrada_feito in registros:
        instante_feito = _ler_instante(entrada_feito)
        instante_fazendo = _ler_instante(entrada_fazendo)
        instante_criacao = _ler_instante(cartao.criado_em)
        tempos.append(
            {
                "cartao": cartao,
                "cycle_time": (
                    _formatar_duracao(instante_feito - instante_fazendo)
                    if instante_fazendo is not None
                    else SEM_DADOS
                ),
                "lead_time": (
                    _formatar_duracao(instante_feito - instante_criacao)
                    if instante_criacao is not None
                    else SEM_DADOS
                ),
            }
        )

    return (
        quadro,
        {
            "data_inicial": periodo[0].isoformat(),
            "data_final": periodo[1].isoformat(),
            "throughput": len(registros),
            "wip": repositorio.contar_wip(quadro.id),
            "tempos": tempos,
        },
        {},
    )


def periodo_padrao():
    hoje = datetime.now(timezone.utc).date()
    return hoje.replace(day=1).isoformat(), hoje.isoformat()


def _validar_periodo(data_inicial, data_final):
    valores = {}
    erros = {}
    for campo, valor, rotulo in (
        ("data_inicial", data_inicial, "data inicial"),
        ("data_final", data_final, "data final"),
    ):
        try:
            data_convertida = date.fromisoformat(valor)
            if data_convertida.isoformat() != valor:
                raise ValueError
            valores[campo] = data_convertida
        except (TypeError, ValueError):
            erros[campo] = f"Informe uma {rotulo} valida no formato AAAA-MM-DD."

    if not erros and valores["data_inicial"] > valores["data_final"]:
        erros["periodo"] = "A data inicial nao pode ser posterior a data final."
    return (valores.get("data_inicial"), valores.get("data_final")), erros


def _ler_instante(valor):
    if valor is None:
        return None
    return datetime.strptime(valor, "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)


def _formatar_duracao(duracao):
    segundos = int(duracao.total_seconds())
    sinal = "-" if segundos < 0 else ""
    segundos = abs(segundos)
    dias, restante = divmod(segundos, 86400)
    horas, restante = divmod(restante, 3600)
    minutos, segundos = divmod(restante, 60)
    unidade_dias = "dia" if dias == 1 else "dias"
    return f"{sinal}{dias} {unidade_dias}, {horas:02d}:{minutos:02d}:{segundos:02d}"
