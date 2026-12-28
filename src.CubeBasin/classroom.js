// Shared by the offline lesson and the Worker contract test.
function bookingLesson(org, metric, group, coach) {
  const data = [
    ['org-a', 'Remy', 500, 'Oct 1'],
    ['org-a', 'Remy', 700, 'Oct 2'],
    ['org-a', 'Nok', 300, 'Oct 3'],
    ['org-a', 'Nok', 300, 'Oct 10'],
    ['org-b', 'Other', 9999, 'Oct 1'],
  ]
  const rows = data.filter(([tenant, name]) => tenant === org && (!coach || name === coach))
  const measure = 'Bookings.' + metric
  const query = {measures:[measure]}
  if(group) {
    query.dimensions=['Bookings.coach']
    query.order={'Bookings.coach':'asc'}
  }
  if(coach) query.filters=[{member:'Bookings.coach',operator:'equals',values:[coach]}]
  const groups = group ? [...new Set(rows.map(r=>r[1]))].sort() : ['Total']
  const answers = groups.map(name=>{
    const subset=rows.filter(r=>!group||r[1]===name)
    const value=metric==='count'?subset.length:subset.reduce((n,r)=>n+r[2],0)
    return [name,value]
  })
  return {rows,answers,body:{query},measure}
}

if(typeof module!=='undefined') module.exports=bookingLesson
if(typeof document!=='undefined'){
  const lab=document.getElementById('bookingLab')
  const find=id=>lab.querySelector('#'+id)
  function render(reset){
    const org=find('tenant').value
    if(reset){
      const options=org==='org-a'?['Remy','Nok']:['Other']
      find('coach').replaceChildren(new Option('All coaches',''),...options.map(s=>new Option(s,s)))
    }
    const lesson=bookingLesson(org,find('metric').value,find('group').checked,find('coach').value)
    find('inputRows').textContent=lesson.rows.map(([,name,amount,date])=>[date,name,amount].join('  ·  ')).join('\n')
    find('payload').textContent='POST /cubejs-api/v1/load\nContent-Type: application/json\nx-organisation-id: '+org+'\n\n'+JSON.stringify(lesson.body,null,2)
    const target=find('answer')
    target.replaceChildren()
    const max=Math.max(...lesson.answers.map(a=>a[1]))
    for(const [name,value] of lesson.answers){
      const label=document.createElement('strong')
      label.textContent=name+' · '+value
      const bar=document.createElement('div')
      bar.style.width=(100*value/max)+'%'
      target.append(label,bar)
    }
  }
  lab.addEventListener('change',e=>render(e.target.id==='tenant'))
  lab.addEventListener('reset',()=>queueMicrotask(()=>render(true)))
  render(true)
}
