let questions=[], current=0, selected=null, locked=false;
const panel=document.getElementById('questionPanel'), subject=panel.dataset.subject;
const questionText=document.getElementById('questionText'), answerGrid=document.getElementById('answerGrid');
const feedback=document.getElementById('feedback'), nextBtn=document.getElementById('nextBtn');
async function loadQuestion(){
  const response=await fetch(`/question-data/${encodeURIComponent(subject)}`);
  questions=await response.json();
  renderQuestion();
}
function renderQuestion(){
  selected=null;locked=false;feedback.textContent='';feedback.className='feedback';nextBtn.disabled=true;
  const q=questions[current];
  document.getElementById('currentNum').textContent=String(current+1).padStart(2,'0');
  document.getElementById('quizProgress').style.width=(current/window.QUIZ_TOTAL*100)+'%';
  questionText.textContent=q.question;answerGrid.innerHTML='';
  q.options.forEach((option,i)=>{
    const button=document.createElement('button');button.className='answer-option';
    button.innerHTML=`<span class="option-letter">${String.fromCharCode(65+i)}</span><span></span>`;
    button.querySelector('span:last-child').textContent=option;
    button.addEventListener('click',()=>chooseAnswer(option,button));answerGrid.appendChild(button);
  });
}
async function chooseAnswer(option,button){
  if(locked)return;locked=true;selected=option;
  const response=await fetch('/answer',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({answer:option})});
  const result=await response.json();const q=questions[current];
  [...answerGrid.children].forEach(btn=>{
    const value=btn.querySelector('span:last-child').textContent;btn.disabled=true;
    if(value===result.correct_answer)btn.classList.add('correct');
    else if(value===selected)btn.classList.add('wrong');
  });
  feedback.textContent=result.correct?`Excellent! "${selected}" is correct.`:`Not quite. You chose "${selected}". The correct answer is "${result.correct_answer}".`;
  feedback.classList.add(result.correct?'good':'bad');nextBtn.disabled=false;
  nextBtn.querySelector('span').textContent='→';
  nextBtn.dataset.finished=String(result.finished);
}
nextBtn.addEventListener('click',()=>{if(!locked)return;if(nextBtn.dataset.finished==='true'){window.location.href='/result';return;}current++;renderQuestion();});
loadQuestion();
