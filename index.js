function cpm(fileContent) {
    const lines = fileContent.split('\n');
    const tasks = {};
    let number = -1;
  
    for (const line of lines) {
      if (line.trim() === "") continue; // Skip empty lines
      const singleElement = line.split(',');
      number++;
  
      if (singleElement.length >= 3) {
        const taskId = 'task' + singleElement[0].trim();
        tasks[taskId] = {
          id: singleElement[0].trim(),
          name: singleElement[1].trim(),
          duration: parseInt(singleElement[2].trim()),
          dependencies: singleElement[3] ? singleElement[3].trim().split(';').map(dep => dep.trim()) : ['-1'],
          ES: 0,
          EF: 0,
          LS: 0,
          LF: 0,
          float: 0,
          isCritical: false,
        };
      }
    }
  
    // FORWARD PASS
    for (const taskFW in tasks) {
      if (tasks.hasOwnProperty(taskFW)) {
        if (tasks[taskFW].dependencies.includes('-1')) {
          tasks[taskFW].ES = 1;
          tasks[taskFW].EF = tasks[taskFW].duration;
        } else {
          for (const k in tasks) {
            if (tasks.hasOwnProperty(k)) {
              for (const dipendenza of tasks[k].dependencies) {
                if (dipendenza !== '-1' && tasks[k].dependencies.length === 1) {
                  tasks[k].ES = parseInt(tasks['task' + dipendenza].EF) + 1;
                  tasks[k].EF = tasks[k].ES + tasks[k].duration - 1;
                } else if (dipendenza !== '-1') {
                  if (parseInt(tasks['task' + dipendenza].EF) > tasks[k].ES) {
                    tasks[k].ES = parseInt(tasks['task' + dipendenza].EF) + 1;
                    tasks[k].EF = tasks[k].ES + tasks[k].duration - 1;
                  }
                }
              }
            }
          }
        }
      }
    }
  
    const aList = Object.keys(tasks);
    const bList = [];
    while (aList.length > 0) {
      bList.push(aList.pop());
    }
  
    // BACKWARD PASS
    for (const taskBW of bList) {
      if (bList.indexOf(taskBW) === 0) {
        tasks[taskBW].LF = tasks[taskBW].EF;
        tasks[taskBW].LS = tasks[taskBW].ES;
      }
  
      for (const dipendenza of tasks[taskBW].dependencies) {
        if (dipendenza !== '-1') {
          if (tasks['task' + dipendenza].LF === 0) {
            tasks['task' + dipendenza].LF = tasks[taskBW].LS - 1;
            tasks['task' + dipendenza].LS = tasks['task' + dipendenza].LF - tasks['task' + dipendenza].duration + 1;
            tasks['task' + dipendenza].float = tasks['task' + dipendenza].LF - tasks['task' + dipendenza].EF;
          }
          if (tasks['task' + dipendenza].LF > tasks[taskBW].LS) {
            tasks['task' + dipendenza].LF = tasks[taskBW].LS - 1;
            tasks['task' + dipendenza].LS = tasks['task' + dipendenza].LF - tasks['task' + dipendenza].duration + 1;
            tasks['task' + dipendenza].float = tasks['task' + dipendenza].LF - tasks['task' + dipendenza].EF;
          }
        }
      }
    }
  
    // PRINTING
    let output = 'task id, task name, duration, ES, EF, LS, LF, float, isCritical\n';
    for (const task in tasks) {
      if (tasks.hasOwnProperty(task)) {
        if (tasks[task].float === 0) {
          tasks[task].isCritical = true;
        }
        output += `${tasks[task].id}, ${tasks[task].name}, ${tasks[task].duration}, ${tasks[task].ES}, ${tasks[task].EF}, ${tasks[task].LS}, ${tasks[task].LF}, ${tasks[task].float}, ${tasks[task].isCritical}\n`;
      }
    }
    return output;
  }
  
  // Example usage (replace with your file reading logic):
  // const fileContent = `1,Task A,3,\n2,Task B,2,1\n3,Task C,4,1;2`;
  // const result = cpm(fileContent);
  // console.log(result);
  
  //To use with a file, you would need to read the file content into the fileContent variable.
  //For node.js, you can use the fs module like this:
  // const fs = require('fs');
  // fs.readFile('cpm.txt', 'utf8', (err, data) => {
  //   if (err) {
  //     console.error(err);
  //     return;
  //   }
  //   const result = cpm(data);
  //   console.log(result);
  // });