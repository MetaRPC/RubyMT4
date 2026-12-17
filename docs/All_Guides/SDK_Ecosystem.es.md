---
title: "Copiar operaciones de MT4 con Ruby y validar el paso de lotes"
description: "Aprende a usar RubyMT4 con RubyCopier. Prueba un multiplicador de 1,5 sin claves y verifica la apertura y el cierre en dos cuentas demo."
---

# Cómo comprobar el volumen de una copia de MT4 con Ruby

La cuenta de origen abre 0,03 lotes. Con un multiplicador de 1,5, la cuenta seguidora recibe una solicitud de 0,045 lotes. Si el bróker solo admite múltiplos de 0,01, el volumen queda entre dos valores válidos. Redondear a 0,05 aumenta la exposición.

[Probar el ejemplo en TryRuby](https://try.ruby-lang.org/playground/#code=%23%20MT4%20%2F%20RubyCopier%0A%23%20Unidades%20de%200%2C001%20lotes.%20Multiplicador%203%2F2.%0Adef%20check%28master_milli%2C%20step_milli%29%0A%20%20valid%20%3D%20%5Bmaster_milli%2C%20step_milli%5D.all%3F%20do%20%7Cn%7C%0A%20%20%20%20n.is_a%3F%28Integer%29%20%26%26%20n.between%3F%281%2C%201_000_000%29%0A%20%20end%0A%20%20return%20%22INPUT%22%20unless%20valid%0A%20%20scaled%20%3D%20master_milli%20%2A%203%0A%20%20scaled%20%25%20%282%20%2A%20step_milli%29%20%3D%3D%200%20%3F%20%22STEP_OK%22%20%3A%20%22CHECK_STEP%22%0Aend%0A%0Aputs%20check%2830%2C%2010%29%0Aputs%20check%2840%2C%2010%29%0Aputs%20check%2830%2C%200%29) · [Comparar los límites del bróker](https://mrpc.pro/tools/copier-sizing?lang=es&utm_source=github&utm_medium=referral&utm_campaign=copier_step_check&utm_content=rubymt4_es_sizing)

Usa solo los datos ficticios. No pegues claves, números de cuenta ni contraseñas en un editor compartido. Pulsa **Run** y cambia el primer argumento de `30` a `40`.

```ruby
# MT4 / RubyCopier
# Unidades de 0,001 lotes. Multiplicador 3/2.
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

| Lotes de origen | Paso del seguidor | Resultado con 1,5× |
| --- | --- | --- |
| 0,03 | 0,01 | `CHECK_STEP` · 0,045 queda entre dos pasos |
| 0,04 | 0,01 | `STEP_OK` · 0,06 es un múltiplo válido |
| 0,03 | 0 | `INPUT` · revisa la ficha del símbolo |

El ejemplo usa milésimas de lote, enteros positivos de hasta un millón y una escala que parte de cero. Comprueba la divisibilidad con la fracción 3/2 antes de redondear. No se conecta a ninguna cuenta ni envía órdenes. Comprueba también el símbolo del seguidor, el tamaño del contrato, el mínimo, el máximo y el margen disponible.

## Qué SDK usar en cada cuenta

`RubyMT4` consulta una cuenta de MT4 en `mt4.mrpc.pro:443`. [`RubyCopier`](https://github.com/MetaRPC/RubyCopier) configura la copia entre cuentas en `copy.mrpc.pro:443`. Ambos usan gRPC con TLS. En el copiador, la clave del propietario se envía en los metadatos `ApiKey` y en `user_key`. No uses `TRIAL` para iniciar una copia.

Tras `ConnectEx`, lee el identificador de sesión en `RubyCopier.to_hyphen_guid(master.account.server_guid)`. Si reutilizas la sesión, pasa el GUID de esa misma cuenta en `id`. No lo confundas con el número de acceso del bróker ni con el identificador de la copia.

## Cómo verificar una copia en demo

1. Usa dos cuentas demo distintas. Confirma la correspondencia de los símbolos y el paso de volumen en el [explorador de MT4](https://mrpc.pro/explorer/mt4-client?lang=es&utm_source=github&utm_medium=referral&utm_campaign=copier_step_check&utm_content=rubymt4_es_explorer).
2. Para reproducir el cálculo, elige `LotMultiplier` con valor 1,5. Con `FixedLot` el volumen es fijo. Una respuesta correcta al iniciar la copia solo confirma la configuración.
3. Comprueba la apertura y el cierre en la cuenta seguidora y revisa el registro del copiador. Si falta una operación, comprueba el rechazo del bróker antes de repetirla. [Ver el diagnóstico](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=es&utm_source=github&utm_medium=referral&utm_campaign=copier_step_check&utm_content=rubymt4_es_video).
4. Comprueba que no queden posiciones abiertas, detén la copia y desconecta los terminales de prueba. Los terminales y el copiador se facturan por separado. [Consultar precios](https://mrpc.pro/?lang=es&utm_source=github&utm_medium=referral&utm_campaign=copier_step_check&utm_content=rubymt4_es_price#pricing).

[Ejemplo de conexión en inglés](https://github.com/MetaRPC/RubyMT4/blob/main/docs/All_Guides/SDK_Ecosystem.md#end-to-end-run-a-strategy-on-the-master-replicate-to-a-follower)
