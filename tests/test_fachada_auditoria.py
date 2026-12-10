"""Testes da implementação do padrão Facade."""

from dataclasses import FrozenInstanceError

import pytest

from catalogo_cenarios import obter_catalogo
from fachada_auditoria import AuditoriaFacade, ResultadoAuditoria


def test_fachada_analisa_cenario_c01():
    """Confirma que a fachada devolve o resultado esperado para C01."""

    resultado = AuditoriaFacade().analisar("C01")

    assert isinstance(resultado, ResultadoAuditoria)
    assert resultado.identificador_cenario == "C01"
    assert resultado.identificadores_nao_conformes == ("U001", "U005")
    assert resultado.chave_confere is True


def test_fachada_analisa_todos_os_cenarios():
    """Verifica que a fachada suporta os dez cenários existentes."""

    fachada = AuditoriaFacade()
    catalogo = obter_catalogo()

    assert len(catalogo) == 10

    for identificador, cenario in catalogo.items():
        resultado = fachada.analisar(identificador)

        assert resultado.identificador_cenario == identificador
        assert resultado.titulo == cenario.titulo
        assert resultado.chave_confere is True
        assert resultado.identificadores_nao_conformes == tuple(
            sorted(cenario.chave_correcao)
        )


def test_fachada_rejeita_cenario_inexistente():
    """Confirma que a fachada não esconde erros do catálogo."""

    with pytest.raises(ValueError, match="não existe"):
        AuditoriaFacade().analisar("C99")


def test_resultado_nao_pode_ser_alterado():
    """Confirma que o resultado é imutável depois de criado."""

    resultado = AuditoriaFacade().analisar("C01")

    with pytest.raises(FrozenInstanceError):
        resultado.titulo = "Título alterado"
