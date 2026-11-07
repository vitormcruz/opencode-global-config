import groovy.json.JsonSlurper
import java.nio.file.Files
import java.nio.file.Path
import java.nio.file.Paths
import org.concordion.integration.junit4.ConcordionRunner
import org.junit.runner.RunWith

@RunWith(ConcordionRunner)
class Adr0013Fixture {
    private static final String SPEC = 'docs/adr/0013-ai-memory-rootless-sidecar.md'
    private static final String BOOTSTRAP = 'src/opencode_config/bootstrap/ai_memory.py'
    private static final String SHARED_AI_MEMORY = 'src/opencode_config/lib/ai_memory.py'
    private static final String PROVISION_TEST = 'tests/bootstrap/test_ai_memory_provision.py'

    private final Path root = Paths
        .get(System.getProperty('repo.root', '.'))
        .toAbsolutePath()

    private String lerArquivo(String relativo) {
        def arquivo = root.resolve(relativo)
        return Files.isRegularFile(arquivo) ? arquivo.getText('UTF-8') : ''
    }

    private String textoDaSecao(String id) {
        def spec = lerArquivo(SPEC)
        def inicio = spec.indexOf("### ${id}:")
        if (inicio < 0) {
            return ''
        }
        def proxima = spec.indexOf('\n### ', inicio + 1)
        return proxima < 0 ? spec.substring(inicio) : spec.substring(inicio, proxima)
    }

    private List<String> celulasTabela(String linha) {
        def texto = linha.trim()
        if (!texto.startsWith('|') || !texto.endsWith('|')) {
            return []
        }
        return texto.substring(1, texto.length() - 1)
            .split(/\s*\|\s*/, -1)
            .collect { celula -> celula.trim() }
    }

    private String textoDaCelula(String celula) {
        def texto = celula.trim()
        def link = texto =~ /^\[([^\]]+)\]\(-\s+["'](?:\?=|c:assert-equals=)[^"']+["']\)$/
        if (link.matches()) {
            return link[0][1]
        }
        def codigo = texto =~ /^`([^`]+)`$/
        return codigo.matches() ? codigo[0][1] : texto
    }

    private Map<String, String> lerValoresEsperados(String id) {
        def linhas = textoDaSecao(id)
            .readLines()
            .findAll { linha -> linha.trim().startsWith('|') }
        if (linhas.size() < 3 || celulasTabela(linhas[0]) != [
            'Entrada',
            'Resultado esperado',
        ]) {
            return [:]
        }

        def valores = [:]
        for (linha in linhas.drop(1)) {
            def campos = celulasTabela(linha)
            if (campos.every { campo -> campo ==~ /:?-{3,}:?/ }) {
                continue
            }
            if (campos.size() != 2) {
                return [:]
            }
            def entrada = textoDaCelula(campos[0])
            def esperado = textoDaCelula(campos[1])
            if (entrada.isEmpty() || esperado.isEmpty() || valores.containsKey(entrada)) {
                return [:]
            }
            valores[entrada] = esperado
        }
        return valores
    }

    private String valorEsperado(String id, String entrada) {
        def valores = lerValoresEsperados(id)
        return valores.containsKey(entrada) ? valores[entrada] : ''
    }

    private boolean tabelaCompleta(String id, String... entradas) {
        def valores = lerValoresEsperados(id)
        return valores['Veredito'] == 'pass' && entradas.every { entrada ->
            valores.containsKey(entrada) && !valores[entrada].isEmpty()
        }
    }

    private boolean constanteContem(String relativo, String nome, String valor) {
        def conteudo = lerArquivo(relativo)
        def inicio = conteudo.indexOf("${nome} =")
        if (inicio < 0) {
            return false
        }
        def proxima = conteudo.indexOf('\n\n', inicio + 1)
        def declaracao = proxima < 0
            ? conteudo.substring(inicio)
            : conteudo.substring(inicio, proxima)
        return declaracao.contains(valor)
    }

    private String trechoDoTeste(String relativo, String nome) {
        def conteudo = lerArquivo(relativo)
        def inicio = conteudo.indexOf("def ${nome}(")
        if (inicio < 0) {
            return ''
        }
        def proxima = conteudo.indexOf('\n@pytest.mark', inicio + 1)
        return proxima < 0 ? conteudo.substring(inicio) : conteudo.substring(inicio, proxima)
    }

    private String trechoDaFuncao(String relativo, String nome) {
        def conteudo = lerArquivo(relativo)
        def inicio = conteudo.indexOf("def ${nome}(")
        if (inicio < 0) {
            return ''
        }
        def proxima = conteudo.indexOf('\ndef ', inicio + 1)
        return proxima < 0 ? conteudo.substring(inicio) : conteudo.substring(inicio, proxima)
    }

    /** Caso "flag", "valor" adjacentes na lista Python, sem depender de formatação. */
    private boolean parPresente(String trecho, String primeiro, String segundo) {
        def normalizado = trecho.replaceAll(/[\s]+/, '')
        return normalizado.contains("\"${primeiro}\",\"${segundo}\"")
    }

    private boolean hardeningPresente(String trecho, String queda, String seguranca, String rootfs) {
        def quedaPartes = queda.split(' ') as List
        def segurancaPartes = seguranca.split(' ') as List
        return quedaPartes.size() == 2
            && segurancaPartes.size() == 2
            && parPresente(trecho, quedaPartes[0], quedaPartes[1])
            && parPresente(trecho, segurancaPartes[0], segurancaPartes[1])
            && trecho.contains("\"${rootfs}\"")
    }

    String verificarA1301() {
        def secao = 'A13-01'
        def opcaoIsolada = valorEsperado(secao, 'Opção de rede isolada')
        def redeIsolada = valorEsperado(secao, 'Nome da rede isolada')
        def redePublicacao = valorEsperado(secao, 'Nome da rede de publicação')
        def markerPublicacao = valorEsperado(secao, 'Marcador da rede de publicação')
        def proxyNome = valorEsperado(secao, 'Nome do proxy')
        def tagProxy = valorEsperado(secao, 'Tag da imagem do proxy')
        def digestAmd64 = valorEsperado(secao, 'Digest linux/amd64 do proxy')
        def digestIndice = valorEsperado(secao, 'Digest do índice OCI do proxy')
        def comandoSocat = valorEsperado(secao, 'Comando socat')
        def publicacao = valorEsperado(secao, 'Publicação do proxy')
        def usuarioServidor = valorEsperado(secao, 'Usuário do servidor em rootless')
        def labelHostPolicy = valorEsperado(secao, 'Label de política do host')
        def valorHostPolicy = valorEsperado(secao, 'Valor da política do servidor em rootless')
        def labelProxy = valorEsperado(secao, 'Label do proxy')
        def valorLabelProxy = valorEsperado(secao, 'Valor do label do proxy')
        def deteccaoRootless = valorEsperado(secao, 'Detecção do modo rootless')
        def quedaCapacidades = valorEsperado(secao, 'Queda de capacidades')
        def opcaoSeguranca = valorEsperado(secao, 'Opção de segurança')
        def rootfsLeitura = valorEsperado(secao, 'Rootfs somente leitura')
        def testePins = valorEsperado(secao, 'Teste dos pins do proxy')
        def testeCriacao = valorEsperado(secao, 'Teste de criação do proxy')
        def entradas = [
            'Opção de rede isolada',
            'Nome da rede isolada',
            'Nome da rede de publicação',
            'Marcador da rede de publicação',
            'Nome do proxy',
            'Tag da imagem do proxy',
            'Digest linux/amd64 do proxy',
            'Digest do índice OCI do proxy',
            'Comando socat',
            'Publicação do proxy',
            'Usuário do servidor em rootless',
            'Label de política do host',
            'Valor da política do servidor em rootless',
            'Label do proxy',
            'Valor do label do proxy',
            'Detecção do modo rootless',
            'Queda de capacidades',
            'Opção de segurança',
            'Rootfs somente leitura',
            'Teste dos pins do proxy',
            'Teste de criação do proxy',
        ]
        if (!tabelaCompleta(secao, entradas as String[])) {
            return 'fail'
        }

        def codigoBootstrap = lerArquivo(BOOTSTRAP)
        def trechoServidor = trechoDaFuncao(BOOTSTRAP, '_run_server')
        def trechoProxy = trechoDaFuncao(BOOTSTRAP, '_run_proxy')
        def validacaoProxy = valorEsperado('A13-02', 'Validação do proxy existente')
        def trechoPoliticaProxy = trechoDaFuncao(BOOTSTRAP, validacaoProxy)
        def blocosPins = trechoDoTeste(PROVISION_TEST, testePins)
        def pinsTestados = [tagProxy, digestAmd64, digestIndice]
            .every { valor -> blocosPins.contains(valor) }
        def socatPartes = comandoSocat.split(' ') as List
        return redeIsolada && redePublicacao && proxyNome && publicacao &&
            constanteContem(BOOTSTRAP, 'AI_MEMORY_NETWORK', redeIsolada) &&
            codigoBootstrap.contains("\"${opcaoIsolada}\"") &&
            constanteContem(BOOTSTRAP, 'AI_MEMORY_PUBLISH_NETWORK', redePublicacao) &&
            constanteContem(BOOTSTRAP, 'AI_MEMORY_PUBLISH_NETWORK_MARKER', markerPublicacao) &&
            constanteContem(BOOTSTRAP, 'AI_MEMORY_PROXY_NAME', proxyNome) &&
            constanteContem(BOOTSTRAP, 'AI_MEMORY_PROXY_IMAGE_TAG', tagProxy) &&
            constanteContem(
                BOOTSTRAP,
                'AI_MEMORY_PROXY_IMAGE_LINUX_AMD64_SHA256',
                digestAmd64,
            ) && constanteContem(
                BOOTSTRAP,
                'AI_MEMORY_PROXY_IMAGE_MANIFEST_SHA256',
                digestIndice,
            ) && socatPartes.every { parte ->
                constanteContem(BOOTSTRAP, 'AI_MEMORY_PROXY_SOCAT_COMMAND', parte)
            } && trechoProxy.contains('"--publish"') &&
            trechoProxy.contains('AI_MEMORY_PROXY_NAME') &&
            trechoPoliticaProxy.contains('binding.get("HostIp") != AI_MEMORY_HOST') &&
            trechoPoliticaProxy.contains(
                'binding.get("HostPort") != str(AI_MEMORY_PORT)',
            ) && trechoPoliticaProxy.contains(
                'host_config.get("NetworkMode") != AI_MEMORY_PUBLISH_NETWORK',
            ) && parPresente(trechoServidor, '--user', usuarioServidor) &&
            constanteContem(BOOTSTRAP, 'AI_MEMORY_HOST_POLICY_LABEL', labelHostPolicy) &&
            trechoServidor.contains("\"${valorHostPolicy}\" if rootless") &&
            constanteContem(BOOTSTRAP, 'AI_MEMORY_PROXY_LABEL', labelProxy) &&
            trechoProxy.contains("=${valorLabelProxy}\"") &&
            constanteContem(BOOTSTRAP, '_ROOTLESS_SECURITY_OPTION', deteccaoRootless) &&
            trechoDaFuncao(BOOTSTRAP, '_detect_rootless_mode')
                .contains('_ROOTLESS_SECURITY_OPTION') &&
            hardeningPresente(trechoServidor, quedaCapacidades, opcaoSeguranca, rootfsLeitura) &&
            hardeningPresente(trechoProxy, quedaCapacidades, opcaoSeguranca, rootfsLeitura) &&
            parPresente(trechoProxy, 'network', 'connect') &&
            pinsTestados &&
            trechoDoTeste(PROVISION_TEST, testeCriacao)
                .contains('AI_MEMORY_PROXY_NAME')
            ? 'pass'
            : 'fail'
    }

    String getVereditoA1301() {
        return verificarA1301()
    }

    String verificarA1302() {
        def secao = 'A13-02'
        def url = valorEsperado(secao, 'URL MCP canônica')
        def resolucao = valorEsperado(secao, 'Resolução do endpoint em rootless')
        def validacaoProxy = valorEsperado(secao, 'Validação do proxy existente')
        def msgServidor = valorEsperado(secao, 'Mensagem de divergência do servidor')
        def msgProxy = valorEsperado(secao, 'Mensagem de divergência do proxy')
        def msgRollback = valorEsperado(secao, 'Mensagem de conclusão do rollback')
        def testeServidor = valorEsperado(secao, 'Teste do servidor em rootless')
        def testeEndpoint = valorEsperado(secao, 'Teste do endpoint resolvido pelo proxy')
        def testeRollback = valorEsperado(secao, 'Teste do rollback rootless')
        def entradas = [
            'URL MCP canônica',
            'Resolução do endpoint em rootless',
            'Validação do proxy existente',
            'Mensagem de divergência do servidor',
            'Mensagem de divergência do proxy',
            'Mensagem de conclusão do rollback',
            'Teste do servidor em rootless',
            'Teste do endpoint resolvido pelo proxy',
            'Teste do rollback rootless',
        ]
        if (!tabelaCompleta(secao, entradas as String[])) {
            return 'fail'
        }

        def codigoBootstrap = lerArquivo(BOOTSTRAP)
        def blocoRollback = trechoDoTeste(PROVISION_TEST, testeRollback)
        return codigoBootstrap.contains('AI_MEMORY_MCP_URL') &&
            constanteContem(SHARED_AI_MEMORY, 'AI_MEMORY_MCP_URL', url) &&
            codigoBootstrap.contains("def ${resolucao}(") &&
            codigoBootstrap.contains("def ${validacaoProxy}(") &&
            codigoBootstrap.contains(msgServidor) &&
            codigoBootstrap.contains(msgProxy) &&
            codigoBootstrap.contains(msgRollback) &&
            trechoDoTeste(PROVISION_TEST, testeServidor).contains('"--user"') &&
            trechoDoTeste(PROVISION_TEST, testeServidor).contains('"--cap-drop"') &&
            trechoDoTeste(PROVISION_TEST, testeEndpoint).contains(
                'AI_MEMORY_MCP_URL.removesuffix("/mcp")',
            ) && blocoRollback.contains('AI_MEMORY_PROXY_NAME') &&
            blocoRollback.contains('AI_MEMORY_PUBLISH_NETWORK')
            ? 'pass'
            : 'fail'
    }

    String getVereditoA1302() {
        return verificarA1302()
    }

    String executarVerificacoes() {
        def verificacoes = [verificarA1301(), verificarA1302()]
        return verificacoes.every { resultado -> resultado == 'pass' }
            ? 'pass'
            : 'fail'
    }

    String getVeredito() {
        return executarVerificacoes()
    }
}
