const fs = require('node:fs'), path = require('node:path'), {pathToFileURL} = require('node:url')
const puppeteer = require('puppeteer')
const dir = path.resolve('src.Rive/bicycle-kicks-remake/html')
async function test() {
  const browser = await puppeteer.launch({headless:true,executablePath:process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'})
  const errors=[],report=[]
  try {
    const jobs=fs.readdirSync(dir).filter(x=>x.endsWith('.html'))
    await Promise.all(Array.from({length:4},async()=>{
      const page=await browser.newPage()
      page.on('pageerror',err=>errors.push([page.url(),err.message]))
      page.on('requestfailed',req=>errors.push([page.url(),req.url()]))
      while(jobs.length){
        const file=jobs.shift()
        await page.goto(pathToFileURL(path.join(dir,file)).href)
        await page.waitForFunction(()=>[...document.querySelectorAll('.mermaid')].every(el=>el.querySelector('svg .node,svg .actor,svg .task,svg .stateGroup,svg .nodes,svg .commit,svg .messageText,svg .block,svg .pieCircle,svg .section,svg .classGroup,svg .entityBox,svg .mindmap-node,svg .label,svg .cluster,svg .flowchart-link')),{timeout:4500}).catch(()=>errors.push([file,'diagram']))
        for(const width of [360,768,1280]){
          await page.setViewport({width,height:820})
          const result=await page.evaluate(()=>({
            overflow:document.documentElement.scrollWidth-innerWidth,
            diagrams:document.querySelectorAll('.mermaid svg').length,
            broken:[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src),
            bad:document.querySelectorAll('.error-icon,.error-text').length
          }))
          report.push({file,width,...result})
          if(result.overflow>1 || result.bad || result.broken.length) errors.push([file,width,result])
          if(/^(40-|README|index)/.test(file))await page.screenshot({path:'build/'+file+'-'+width+'.png'})
        }
      }
      await page.close()
    }))
    console.log(report.length,'viewport tests,',report.filter(r=>r.width===360).reduce((n,r)=>n+r.diagrams,0),'diagrams',errors.length,'failures')
    fs.writeFileSync('build/book-layout.json',JSON.stringify({report,errors},null,2))
    console.log(errors.slice(0,5))
    if(errors.length) process.exitCode=1
  }finally{await browser.close()}
}
test().catch(e=>{console.error(e);process.exitCode=1})
