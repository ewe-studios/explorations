// All source paths, comments and signatures are untrusted text.
;(() => {
  const table = document.querySelector('#files')
  const input = document.querySelector('#filter')
  const mode = document.querySelector('#mode')
  const more = document.querySelector('#more')
  const result = document.querySelector('#result')
  const add = (parent, tag, content) => {
    const el = document.createElement(tag)
    if (content) el.textContent = content
    parent.appendChild(el)
    return el
  }
  const row = (container, file, line, signature, description) => {
    const p = add(container, 'div')
    const link = add(p, 'a', String(line))
    link.href = file + '#L' + line
    add(p, 'code', signature)
    if (description) add(p, 'small', description)
  }
  let items, cursor
  function show() {
    for (const [path, kind, labels, flags] of items.slice(
      cursor,
      cursor + 50,
    )) {
      const details = add(table, 'details')
      const url =
        table.dataset.repo + path.split('/').map(encodeURIComponent).join('/')
      const summary = add(details, 'summary', path)
      add(
        summary,
        'small',
        kind +
          ' · ' +
          labels.length +
          ' declarations · ' +
          flags.length +
          ' other matches',
      )
      const render = () => {
        if (!details.open || details.childElementCount > 1) return
        add(details, 'a', 'Open pinned file').href = url
        if (labels.length) add(details, 'h3', 'Declarations')
        for (const [line, owner, sig, description] of labels) {
          row(
            details,
            url,
            line,
            (owner ? owner + ' · ' : '') + sig,
            description,
          )
        }
        if (flags.length)
          add(details, 'h3', 'Route, flag and environment references')
        for (const [line, match] of flags) row(details, url, line, match)
      }
      details.addEventListener('toggle', render)
      details.open = items.length <= 5
      render()
    }
    cursor = Math.min(items.length, cursor + 50)
    more.hidden = cursor >= items.length
    result.textContent = cursor + ' of ' + items.length + ' files'
  }
  function filter() {
    const words = input.value.trim().toLowerCase().split(/\s+/)
    items = []
    cursor = 0
    table.replaceChildren()
    for (const [path, data] of Object.entries(sourceFiles)) {
      const [kind, decls, refs] = data || ['path only', [], []]
      if (mode.value !== 'all' && kind !== mode.value) continue
      const terms = words.filter((word) => !path.toLowerCase().includes(word))
      const match = (arr) => {
        const s = arr.join(' ').toLowerCase()
        return terms.every((t) => s.includes(t))
      }
      const a = terms.length ? decls.filter(match) : decls
      const b = terms.length ? refs.filter(match) : refs
      if (!terms.length || a.length || b.length) items.push([path, kind, a, b])
    }
    show()
  }
  input.value = new URLSearchParams(location.search).get('q') ?? ''
  document.querySelector('#search').addEventListener('submit', (event) => {
    event.preventDefault()
    filter()
  })
  mode.addEventListener('change', filter)
  more.addEventListener('click', show)
  filter()
})()
