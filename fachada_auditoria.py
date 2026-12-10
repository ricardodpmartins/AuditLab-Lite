"""Interface simplificada para a análise dos cenários de auditoria."""

from dataclasses import dataclass

from catalogo_cenarios import obter_cenario
from regras_auditoria import analisar_cenario


@dataclass(frozen=True)
class ResultadoAuditoria:
    """Guarda os resultados de uma análise realizada pela fachada."""

    identificador_cenario: str
    titulo: str
    identificadores_nao_conformes: tuple[str, ...]
    chave_confere: bool


class AuditoriaFacade:
    """Permite analisar cenários sem coordenar diretamente os módulos internos."""

    def analisar(self, identificador: str) -> ResultadoAuditoria:
        """Obtém o cenário, executa a análise e organiza o resultado."""

        # O catálogo constrói o cenário através do Builder já implementado.
        cenario = obter_cenario(identificador)

        # O motor de regras identifica os elementos que não cumprem a política.
        identificadores = analisar_cenario(cenario)

        # A comparação utiliza a análise já efetuada, sem repetir as regras.
        chave_confere = identificadores == set(cenario.chave_correcao)

        # A ordenação permite obter resultados estáveis entre execuções.
        return ResultadoAuditoria(
            identificador_cenario=cenario.identificador,
            titulo=cenario.titulo,
            identificadores_nao_conformes=tuple(sorted(identificadores)),
            chave_confere=chave_confere,
        )
