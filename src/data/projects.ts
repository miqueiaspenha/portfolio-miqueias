/** Resumos baseados no currículo, sem código ou dados internos dos projetos. */
export const projects = [
  {
    id: 'dados-offline',
    title: 'Dados disponíveis além da conexão',
    category: 'Microcrédito · Backend',
    summary:
      'Cargas de dados e APIs para apoiar agentes de microcrédito no uso de tablets com funcionamento offline.',
    context:
      'Os agentes precisam consultar informações durante operações offline. As cargas também precisam contemplar dados necessários que vão além da carteira atual de cada agente.',
    contribution:
      'Atuei no desenvolvimento e na manutenção das cargas e das APIs REST que as disponibilizam. Ajustei a lógica que restringia as informações à carteira atual, além de criar testes unitários, aprimorar validações e refatorar código.',
    outcome:
      'As cargas passaram a contemplar as informações necessárias independentemente da carteira atual dos agentes.',
    technologies: ['C#', '.NET', 'APIs REST'],
  },
  {
    id: 'agenda-assincrona',
    title: 'Agenda com processamento assíncrono',
    category: 'Microcrédito · APIs',
    summary:
      'Desenvolvimento de uma API de agenda para gerenciar os compromissos dos agentes de microcrédito.',
    context:
      'A operação demanda o gerenciamento dos compromissos dos agentes por meio de uma API com processamento assíncrono.',
    contribution:
      'Desenvolvi uma API de agenda com processamento assíncrono para atender a esse gerenciamento.',
    technologies: ['C#', '.NET', 'APIs REST', 'Processamento assíncrono'],
  },
  {
    id: 'integracoes-academicas',
    title: 'Sistemas escolares conectados',
    category: 'Educação · Integração',
    summary:
      'Integrações com RM TOTVS e evolução de sistemas internos para processos acadêmicos e administrativos.',
    context:
      'Sistemas internos e portais precisam sincronizar informações acadêmicas e administrativas com o RM TOTVS, enquanto o código legado continua em evolução.',
    contribution:
      'Trabalhei no desenvolvimento e na manutenção desses sistemas e nas integrações com RM TOTVS. Como líder técnico, também atuei na definição de arquiteturas, revisão de código e acompanhamento da equipe.',
    technologies: ['PHP', 'Laravel', 'CodeIgniter', 'RM TOTVS'],
  },
];
