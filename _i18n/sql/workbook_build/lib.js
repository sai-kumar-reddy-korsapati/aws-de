const PATTERNS=[],QUESTIONS=[],CONCEPTS=[];
function P(id,name,icon,learn,template,clues){PATTERNS.push({id,name,icon,learn,template,clues});}
function Q(q){QUESTIONS.push(q);}
function K(group,q,a,o={}){CONCEPTS.push(Object.assign({group,q,a},o));}
module.exports={P,Q,K,PATTERNS,QUESTIONS,CONCEPTS};
