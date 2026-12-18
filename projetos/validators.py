from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _

def validar_minimo_palavras(value):
    if value:
        palavras = 0
        for char in value:
            if char == " ":
                palavras += 1
        palavras += 1
        if palavras < 20:
            raise ValidationError(
                _("O resumo deve ter no mínimo 20 palavras (foram informadas %(palavras)s)."),
                params={"palavras": palavras},
            )

def validar_tamanho_arquivo(value):
    tamanho_maximo = 10 * 1024 * 1024
    if value.size > tamanho_maximo:
        raise ValidationError(
            _("O arquivo não pode ser maior que 10mb (tamanho inserido: %(tamanho)smb)."),
            params={"tamanho": (value.size / 1024 / 1024)}
        )