export default class DataAdapter {
  static hojeParaString(): string {
    const hoje = new Date()
    hoje.setHours(hoje.getHours() - 3)
    const hojeString = hoje.toISOString().split('T')[0]
    if (hojeString) {
      return hojeString
    }
    return ''
  }

  static emFormatoBrasileiro(dataEmFormatoAmericano: string): string {
    const [ano, mes, data] = dataEmFormatoAmericano.split('-')
    const dataFormatada = data?.padStart(2, '0')
    const mesFormatado = mes?.padStart(2, '0')
    return `${dataFormatada}/${mesFormatado}/${ano}`
  }
}
