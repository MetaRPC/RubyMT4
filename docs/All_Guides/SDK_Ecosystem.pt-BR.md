---
title: "Cópia de operações no MT4 com Ruby e passo de lote"
description: "Aprenda a usar RubyMT4 com RubyCopier. Teste um multiplicador de 1,5 sem chaves e confira a abertura e o fechamento em duas contas de demonstração."
---

# Como conferir o volume de uma cópia no MT4 com Ruby

A conta de origem abre 0,03 lote. Com um multiplicador de 1,5, a conta seguidora recebe uma solicitação de 0,045 lote. Se a corretora aceita apenas múltiplos de 0,01, esse volume fica entre dois valores válidos. Arredondar para 0,05 aumenta a exposição.

[Testar no TryRuby](https://try.ruby-lang.org/playground/#code=%23%20MT4%20%2F%20RubyCopier%0A%23%20Unidades%20de%200%2C001%20lote.%20Multiplicador%203%2F2.%0Adef%20check%28master_milli%2C%20step_milli%29%0A%20%20valid%20%3D%20%5Bmaster_milli%2C%20step_milli%5D.all%3F%20do%20%7Cn%7C%0A%20%20%20%20n.is_a%3F%28Integer%29%20%26%26%20n.between%3F%281%2C%201_000_000%29%0A%20%20end%0A%20%20return%20%22INPUT%22%20unless%20valid%0A%20%20scaled%20%3D%20master_milli%20%2A%203%0A%20%20scaled%20%25%20%282%20%2A%20step_milli%29%20%3D%3D%200%20%3F%20%22STEP_OK%22%20%3A%20%22CHECK_STEP%22%0Aend%0A%0Aputs%20check%2830%2C%2010%29%0Aputs%20check%2840%2C%2010%29%0Aputs%20check%2830%2C%200%29) · [Comparar os limites da corretora](https://mrpc.pro/tools/copier-sizing?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=copier_step_check&utm_content=rubymt4_pt_sizing)

Use somente os dados fictícios. Nunca cole chaves, números de conta ou senhas no editor compartilhado. Clique em **Run** e altere o primeiro argumento de `30` para `40`.

```ruby
# MT4 / RubyCopier
# Unidades de 0,001 lote. Multiplicador 3/2.
def check(master_milli, step_milli)
  valid = [master_milli, step_milli].all? do |n|
    n.is_a?(Integer) && n.between?(1, 1_000_000)
  end
  return "INPUT" unless valid
  scaled = master_milli * 3
  scaled % (2 * step_milli) == 0 ? "STEP_OK" : "CHECK_STEP"
end

puts check(30, 10)
puts check(40, 10)
puts check(30, 0)
```

| Lotes na origem | Passo na seguidora | Resultado com 1,5× |
| --- | --- | --- |
| 0,03 | 0,01 | `CHECK_STEP` · 0,045 fica entre dois passos |
| 0,04 | 0,01 | `STEP_OK` · 0,06 é um múltiplo válido |
| 0,03 | 0 | `INPUT` · confira a especificação do ativo |

O exemplo usa milésimos de lote, inteiros positivos até um milhão e uma escala que começa em zero. O cálculo usa a fração 3/2 para verificar a divisibilidade antes de arredondar. O código não acessa contas nem envia ordens. Verifique também o ativo na conta seguidora, o tamanho do contrato, os volumes mínimo e máximo e a margem disponível.

## Qual SDK usar em cada etapa

`RubyMT4` consulta uma conta MT4 em `mt4.mrpc.pro:443`. [`RubyCopier`](https://github.com/MetaRPC/RubyCopier) configura a cópia entre contas em `copy.mrpc.pro:443`. Ambos usam gRPC com TLS. O copiador envia a chave do proprietário nos metadados `ApiKey` e no campo `user_key`. Não use `TRIAL` para iniciar a cópia.

Depois de `ConnectEx`, consulte o identificador da sessão em `RubyCopier.to_hyphen_guid(master.account.server_guid)`. Para reutilizar a sessão, informe o GUID da mesma conta em `id`. O número da conta na corretora e o identificador da cópia têm outras funções.

## Como confirmar a cópia na demonstração

1. Use duas contas de demonstração distintas. Confira o mapeamento de símbolos e o passo de volume no [explorador do MT4](https://mrpc.pro/explorer/mt4-client?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=copier_step_check&utm_content=rubymt4_pt_explorer).
2. Para reproduzir o cálculo, use `LotMultiplier` com valor 1,5. Com `FixedLot`, o lote é fixo. Uma resposta de sucesso ao iniciar a cópia confirma apenas a configuração.
3. Confira a abertura e o fechamento na conta seguidora e examine o registro do copiador. Se faltar uma operação, verifique a resposta da corretora antes de repetir a ordem. [Ver diagnóstico](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=copier_step_check&utm_content=rubymt4_pt_video).
4. Verifique se há posições abertas, encerre o teste, pare a cópia e desconecte os terminais de demonstração. Os terminais e o copiador são cobrados separadamente. [Consultar preços](https://mrpc.pro/?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=copier_step_check&utm_content=rubymt4_pt_price#pricing).

[Exemplo de conexão em inglês](https://github.com/MetaRPC/RubyMT4/blob/main/docs/All_Guides/SDK_Ecosystem.md#end-to-end-run-a-strategy-on-the-master-replicate-to-a-follower)
