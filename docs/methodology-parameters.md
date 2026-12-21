# Parâmetros metodológicos — versão 1.0.1

Baseline científico: 1.0.0-rc5. Unidade de análise: artigo de periódico científico, 2010–2025, com pelo menos uma afiliação institucional brasileira. Artigos originais e revisões são elegíveis; trabalhos de eventos, editoriais e resenhas não são. PD é exclusivo; AW agrega AW e PD_AW. O cenário ampliado mantém 79 registros pendentes para análise de sensibilidade.

## Ano analítico

Ordem de precedência: correção temporal específica registrada por identificador; ano bibliográfico indexado; ano extraído da data de publicação. O módulo scripts/temporal.py verifica unicidade, presença no corpus, correspondência com o ano de referência da proposta, ausência de anos nulos e intervalo 2010–2025. A origem e o estado da validação temporal são registrados. Correções individuais permanecem privadas. Executar sem a opção de otimização -O, pois os controles utilizam assert.

## Indicadores

Redes não direcionadas, projeção por artigo, contagem integral e normalização de chaves sem acentos e pontuação. Bradford aproxima terços por fronteiras cumulativas de grupos de produtividade sem separar empates; desempate de apresentação por título. HHI utiliza participações por periódico; CR5 utiliza os cinco primeiros.

## Rarefação e reamostragem

Amostragem sem reposição de PD ao tamanho de AW, 10.000 iterações por cenário, gerador NumPy default_rng único, semente 20261212, estrito antes de ampliado, quantis 2,5% e 97,5%, proporções empíricas de cauda com correção +1. Procedimento exploratório, não teste confirmatório populacional. A equiparação do tamanho não elimina diferenças de composição.

## Reprodução

config/methodology.json externaliza constantes. Decisões humanas, correções e autoridades permanecem privadas. Alterações nos parâmetros, ordem dos registros ou sequência de execução podem constituir novo experimento. Executar make validate-private no ambiente autorizado. O pacote público não inclui os insumos congelados nem resultados nominais. O dicionário completo dos 49 arquivos não integra esta distribuição.
