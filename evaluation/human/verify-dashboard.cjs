// Run with node after installing the Playground's Playwright dependency and Chromium.
const { chromium } = require('../../ephemeral-agents/examples/example-app/node_modules/playwright')
const { pathToFileURL } = require('node:url')
const assert = require('node:assert/strict')

const event = (s, event, detail = '') => ({s, event, detail})
const report = (trial, answers, events, version = 2) => ({
  name: trial + '.json',
  mimeType: 'application/json',
  buffer: Buffer.from(JSON.stringify({version, trial, events, answers}))
})

async function verify() {
  const browser = await chromium.launch({ channel: process.env.CHROME_CHANNEL })
  try {
    const page = await browser.newPage()
    await page.goto(pathToFileURL(__dirname + '/dashboard.html').href)
    async function load(files) {
      await page.locator('#files').setInputFiles(files)
      await page.waitForFunction(() => !document.querySelector('#files').value)
    }
    const text = id => page.locator('#' + id).innerText()
    await load([report('new', {choice: 'skip', friction: 'binding'}, [
      event(2, 'baseline', 'unchanged starter'), event(6, 'ready', 'approval'),
      event(7, 'attempt'), event(8, 'passed', 'approval')
    ])])
    assert.match(await text('steps'), /approval\s+0m 6s\s+0m 8s\s+1\s+0\s+0/)
    assert.match(await text('steps'), /Unscored starter checks: 1/)
    assert.match(await text('blocks'), /binding\s+1\s+0/)
    assert.match(await text('intent'), /No adoption answers/)
    await load([
      report('yes', {choice: 'try this library'}, [event(2,'stuck','binding'), event(34,'resolved')]),
      report('no', {choice: 'build it myself'}, []),
      report('old', {}, [event(2,'failed','approval')], 1)
    ])
    assert.match(await text('steps'), /approval\s+0m 6s\s+0m 8s\s+1\s+0\s+1/)
    assert.match(await text('blocks'), /binding\s+1\s+1\s+1\s+0m 32s/)
    assert.match(await text('intent'), /1 of 2 respondents/)
    assert.match(await text('intent'), /2 answered · 1 skipped · 1 missing/)
    console.log('Dashboard checks passed')
  } finally {
    await browser.close()
  }
}
verify().catch(error => { console.error(error); process.exitCode = 1 })
