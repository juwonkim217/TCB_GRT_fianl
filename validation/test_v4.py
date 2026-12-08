from playwright.sync_api import sync_playwright
from pathlib import Path
import shutil
import json
root=Path(__file__).resolve().parents[1]; results=[]
def check(name, ok):
    results.append({'test':name,'pass':bool(ok)}); print('PASS' if ok else 'FAIL',name,flush=True)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=shutil.which('chromium') or pw.chromium.executable_path,headless=True,args=['--no-sandbox','--disable-webgl'])
    page=b.new_page(viewport={'width':1450,'height':1000},accept_downloads=True); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.set_content((root/'TCB_GRT_Final_v4.0.html').read_text(),wait_until='load',timeout=30000)
    for name,v in page.evaluate('TCBControl.tests()'):check(name,v)
    check('27 unique FEA combinations',page.evaluate('FEAData.length===27 && new Set(FEAData.map(r=>[r.T,r.F,r.t].join())).size===27'))
    page.select_option('#feaAxis','F');page.select_option('#feaT','400');page.select_option('#feat','10');page.select_option('#feaMetric','warpage')
    check('arbitrary FEA slice',page.evaluate("document.getElementById('feachart').data[0].x.join(',')==='10,30,50' && document.getElementById('feachart').data[0].y.every(v=>v===.0591)"))
    page.click('#mExample');check('synthetic example marked','합성 예제' in page.locator('#mStatus').inner_text())
    check('Rth comparison 1.5x','1.500×' in page.locator('#mCompare').inner_text())
    page.select_option('#mCA','k');page.select_option('#mPA','k');page.click('#mAnalyze');check('same correction cancels','1.500×' in page.locator('#mCompare').inner_text())
    with page.expect_download() as dl:page.click('#mExport')
    check('analysis CSV export',dl.value.suggested_filename=='GRT_regression_results.csv')
    page.locator('#mPTA').fill('0,2\n0,3\n0,4');page.click('#mAnalyze');check('invalid repeated x rejected',page.locator('#mExport').is_disabled())
    page.click('#mExample');page.locator('#measurement').screenshot(path=str(root/'validation/preview_regression.png'),timeout=15000)
    page.clock.install();page.click('#run');page.clock.run_for(32000)
    check('process completes',page.evaluate('TCBControl.measurementReady()'))
    page.click('#labCal');page.clock.run_for(8000);check('calibration four samples',page.evaluate('GRTLab.state().samples.length===4'))
    page.click('#labSweep');page.click('#labExtract');check('legacy Rth preserved',page.locator('#labRth').inner_text()=='90.31')
    page.evaluate("document.getElementById('ratio').value=2;document.getElementById('ratio').dispatchEvent(new Event('input'))")
    check('adjustable ratio',page.locator('#ratioVal').inner_text()=='2.0×' and abs(float(page.locator('#labOtherTemp').inner_text().split()[0])-2*float(page.locator('#labBaseTemp').inner_text().split()[0]))<.02)
    check('no JavaScript runtime errors',not errors); print(errors,flush=True)
    b.close()
(root/'validation/test_results_v4.json').write_text(json.dumps(results,ensure_ascii=False,indent=2))
