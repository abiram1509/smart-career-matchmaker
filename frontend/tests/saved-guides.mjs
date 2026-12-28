import {chromium, expect} from '@playwright/test';
import {createServer} from 'vite';
import {fileURLToPath} from 'node:url';
const server=await createServer({root:fileURLToPath(new URL('../',import.meta.url)),configFile:false,resolve:{preserveSymlinks:true},server:{host:'127.0.0.1',port:5179}});
let browser;
const errors=[];
try {
 await server.listen();
 browser=await chromium.launch({channel:process.env.BROWSER_CHANNEL || 'msedge'});
 const page=await browser.newPage({viewport:{width:1440,height:900}});
 page.on('pageerror',e=>errors.push(e.message));
 page.on('console',m=>{if(m.type()==='error')errors.push(m.text())});
 const resource={title:'SQL basics',type:'course',url:'https://example.org/sql'};
 const match={job:{id:'1',title:'Analyst',company:'Example',skills:{SQL:6},location:'Remote',type:'Internship',source:'Example',description:'Practice SQL'},match_score:75,matched_skills:[],gaps:[{skill:'SQL',actual:3,required:6,delta:3,assessed:true,resources:[resource]}]};
 const fixtures={'auth/me':{user:{id:'a',role:'student',name:'Demo Student'}},health:{job_count:1,salary_count:0,events:[]},'quiz/questions':{questions:[],tracks:{}},'assessment/catalog':{tracks:{}},'student/a/profile':{skill_vector:{SQL:3}},match:[match]};
 await page.route('**/api/**',route=>route.fulfill({json:fixtures[new URL(route.request().url()).pathname.slice(5)]??[]}));
 const button=name=>page.getByRole('button',{name,exact:true});
 const check=async name=>{await expect(button(name)).toBeVisible(); console.log('Visible:',name)};
 await page.goto(server.resolvedUrls.local[0]);
 await button('My learning').click({timeout:7000});
 await expect(page.getByText('SQL basics',{exact:false}).first()).toBeVisible();
 await check('Save resource');
 await button('Save resource').click();
 await check('Remove resource');
 await page.reload();
 await button('My learning').click({timeout:7000});
 await check('Remove resource');
 await button('Saved Guides').click();
 await expect(page.getByText(/SQL basics/).first()).toBeVisible();
 await button('Remove resource').click();
 await expect(page.getByText('No saved guides yet.')).toBeVisible();
 console.log('Empty after removal');
 await page.reload();
 await button('Saved Guides').click({timeout:7000});
 await expect(page.getByText('No saved guides yet.')).toBeVisible();
 console.log('Empty after reload');
 expect(errors).toEqual([]);
} catch(error) {
 console.error(error.message);process.exitCode=1;
} finally {
 setTimeout(()=>process.exit(process.exitCode||0),2500).unref();
 console.log('Browser errors:',errors);
 await browser?.close();await server.close();
}
