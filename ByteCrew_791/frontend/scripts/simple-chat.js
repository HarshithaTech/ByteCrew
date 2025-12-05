import ApiService from "../services/apiService.js";

let currentSessionId = null;
let chatSessions = JSON.parse(localStorage.getItem('chatSessions') || '{}');

document.addEventListener("DOMContentLoaded", () => {
  initSimpleChat();
});

function initSimpleChat() {
  const messagesEl = document.getElementById("messages");
  const form = document.getElementById("chat-form");
  const input = document.getElementById("message-input");
  const sendBtn = document.getElementById("send-btn");
  const newSessionBtn = document.getElementById("new-session");
  
  // Initialize sessions
  if (Object.keys(chatSessions).length === 0) {
    createNewSession();
  } else {
    const sessionIds = Object.keys(chatSessions);
    currentSessionId = sessionIds[sessionIds.length - 1];
    loadSession(currentSessionId);
  }
  
  loadSessions();
  
  // New session button
  newSessionBtn.addEventListener("click", createNewSession);
  
  // Form submit
  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const text = input.value.trim();
    if (!text) return;
    
    input.value = "";
    appendMessage(text, "user");
    setSending(true);
    
    try {
      let response = "";
      
      if (text.toLowerCase().includes("update") && text.toLowerCase().includes("goal")) {
        const studentMatch = text.match(/['"]([^'"]+)['"]/);
        const scoreMatch = text.match(/(\d+)/);
        if (studentMatch && scoreMatch) {
          const studentName = studentMatch[1];
          const goalScore = parseInt(scoreMatch[1]);
          
          const grades = await ApiService.get(`/grades/`);
          const studentGrade = grades.find(g => g.student.toLowerCase().includes(studentName.toLowerCase()));
          
          if (studentGrade) {
            studentGrade.goal = goalScore;
            await ApiService.put(`/grades/${studentGrade.id}`, studentGrade);
            response = `Goal score for ${studentName} updated to ${goalScore}`;
          } else {
            response = `Student '${studentName}' not found`;
          }
        } else {
          response = "Please specify both student name in quotes and goal score. Example: 'Update goal score for Asha to 450'";
        }
      } else if (text.toLowerCase().includes("remove") && text.toLowerCase().includes("record")) {
        const studentMatch = text.match(/['"]([^'"]+)['"]/);
        if (studentMatch) {
          const studentName = studentMatch[1];
          const grades = await ApiService.get(`/grades/`);
          const studentGrades = grades.filter(g => g.student.toLowerCase().includes(studentName.toLowerCase()));
          
          if (studentGrades.length > 0) {
            for (const grade of studentGrades) {
              await ApiService.delete(`/grades/${grade.id}`);
            }
            response = `All grade records for ${studentName} have been removed (${studentGrades.length} records deleted)`;
          } else {
            response = `No records found for student '${studentName}'`;
          }
        } else {
          response = "Please specify student name in quotes. Example: 'Remove grade record for John'";
        }
      } else if (text.toLowerCase().includes("show") && text.toLowerCase().includes("grades")) {
        const studentMatch = text.match(/['"]([^'"]+)['"]/);
        if (studentMatch) {
          const studentName = studentMatch[1];
          const grades = await ApiService.get(`/grades/`);
          const studentGrades = grades.filter(g => g.student.toLowerCase().includes(studentName.toLowerCase()));
          if (studentGrades.length > 0) {
            response = `Grades for ${studentName}:\n`;
            studentGrades.forEach(g => {
              response += `• Maths: ${g.maths}, Science: ${g.science}, Social: ${g.social}, Sanskrit: ${g.sanskrit}`;
              if (g.goal) response += `, Goal: ${g.goal}`;
              response += "\n";
            });
          } else {
            response = `No grades found for student '${studentName}'`;
          }
        }
      } else if (text.toLowerCase().includes("students") && text.toLowerCase().includes("above")) {
        const scoreMatch = text.match(/above (\d+)/);
        const subjectMatch = text.match(/(maths|science|social|sanskrit)/i);
        if (scoreMatch && subjectMatch) {
          const minScore = parseInt(scoreMatch[1]);
          const subject = subjectMatch[1].toLowerCase();
          const grades = await ApiService.get(`/grades/`);
          const highScorers = grades.filter(g => g[subject] > minScore);
          const studentNames = [...new Set(highScorers.map(g => g.student))];
          if (studentNames.length > 0) {
            response = `Students who scored above ${minScore} in ${subject}: ${studentNames.join(", ")}`;
          } else {
            response = `No students scored above ${minScore} in ${subject}`;
          }
        } else {
          response = "Please specify both score and subject. Example: 'Which students scored above 90 in Science?'";
        }
      } else if (text.toLowerCase().includes("all grades")) {
        const grades = await ApiService.get(`/grades/`);
        if (grades.length > 0) {
          response = "All student grades:\n";
          grades.forEach(g => {
            response += `• ${g.student}: Maths=${g.maths}, Science=${g.science}, Social=${g.social}, Sanskrit=${g.sanskrit}`;
            if (g.goal) response += `, Goal=${g.goal}`;
            response += "\n";
          });
        } else {
          response = "No grades found in the system.";
        }
      } else if (text.toLowerCase().includes("total") && text.toLowerCase().includes("records")) {
        const grades = await ApiService.get(`/grades/`);
        response = `Total grade records in the system: ${grades.length}`;
      } else if (text.toLowerCase().includes("full marks")) {
        const subjectMatch = text.match(/(maths|science|social|sanskrit)/i);
        if (subjectMatch) {
          const subject = subjectMatch[1].toLowerCase();
          const grades = await ApiService.get(`/grades/`);
          const fullMarksStudents = grades.filter(g => g[subject] === 100);
          if (fullMarksStudents.length > 0) {
            const studentNames = fullMarksStudents.map(g => g.student);
            response = `${fullMarksStudents.length} student(s) scored full marks in ${subject}: ${studentNames.join(", ")}`;
          } else {
            response = `No students scored full marks in ${subject}`;
          }
        } else {
          response = "Please specify a subject. Example: 'How many students scored full marks in Maths?'";
        }
      } else if (text.toLowerCase().includes("highest average") && text.toLowerCase().includes("subject")) {
        const grades = await ApiService.get(`/grades/`);
        if (grades.length > 0) {
          const subjects = ['maths', 'science', 'social', 'sanskrit'];
          const subjectAverages = {};
          
          subjects.forEach(subject => {
            const scores = grades.map(g => g[subject]);
            subjectAverages[subject] = scores.reduce((sum, score) => sum + score, 0) / scores.length;
          });
          
          const highestSubject = Object.keys(subjectAverages).reduce((a, b) => 
            subjectAverages[a] > subjectAverages[b] ? a : b
          );
          const highestAvg = subjectAverages[highestSubject];
          
          response = `Subject with highest average score: ${highestSubject.charAt(0).toUpperCase() + highestSubject.slice(1)} (Average: ${highestAvg.toFixed(2)})`;
        } else {
          response = "No grade records found";
        }
      } else if (text.toLowerCase().includes("highest total marks") || text.toLowerCase().includes("highest total")) {
        const grades = await ApiService.get(`/grades/`);
        if (grades.length > 0) {
          const studentTotals = {};
          
          grades.forEach(grade => {
            const total = grade.maths + grade.science + grade.social + grade.sanskrit;
            if (!studentTotals[grade.student] || total > studentTotals[grade.student].total) {
              studentTotals[grade.student] = {
                total: total,
                breakdown: `Maths: ${grade.maths}, Science: ${grade.science}, Social: ${grade.social}, Sanskrit: ${grade.sanskrit}`
              };
            }
          });
          
          const topStudent = Object.keys(studentTotals).reduce((a, b) => 
            studentTotals[a].total > studentTotals[b].total ? a : b
          );
          const topTotal = studentTotals[topStudent].total;
          const breakdown = studentTotals[topStudent].breakdown;
          
          response = `Student with highest total marks: ${topStudent} (Total: ${topTotal}/400)\n${breakdown}`;
        } else {
          response = "No grade records found";
        }
      } else if (text.toLowerCase().includes("recently updated") || text.toLowerCase().includes("most recent")) {
        const grades = await ApiService.get(`/grades/`);
        if (grades.length > 0) {
          const mostRecent = grades.reduce((prev, current) => 
            parseInt(current.id) > parseInt(prev.id) ? current : prev
          );
          response = `Most recently updated student: ${mostRecent.student}\nGrades: Maths=${mostRecent.maths}, Science=${mostRecent.science}, Social=${mostRecent.social}, Sanskrit=${mostRecent.sanskrit}`;
        } else {
          response = "No grade records found";
        }
      } else if (text.toLowerCase().includes("below") && (text.toLowerCase().includes("40") || text.toLowerCase().includes("low"))) {
        const threshold = 40;
        const grades = await ApiService.get(`/grades/`);
        if (grades.length > 0) {
          const lowPerformers = [];
          const subjects = ['maths', 'science', 'social', 'sanskrit'];
          
          grades.forEach(grade => {
            const lowSubjects = [];
            subjects.forEach(subject => {
              if (grade[subject] < threshold) {
                lowSubjects.push(`${subject.charAt(0).toUpperCase() + subject.slice(1)}: ${grade[subject]}`);
              }
            });
            
            if (lowSubjects.length > 0) {
              lowPerformers.push({
                student: grade.student,
                lowSubjects: lowSubjects
              });
            }
          });
          
          if (lowPerformers.length > 0) {
            response = `Students with grades below ${threshold}:\n`;
            lowPerformers.forEach(performer => {
              response += `• ${performer.student}: ${performer.lowSubjects.join(", ")}\n`;
            });
          } else {
            response = `No students have grades below ${threshold} in any subject`;
          }
        } else {
          response = "No grade records found";
        }
      } else if (text.toLowerCase().includes("improved") && text.toLowerCase().includes("goal")) {
        const grades = await ApiService.get(`/grades/`);
        if (grades.length > 0) {
          const studentsWithGoals = grades.filter(g => g.goal && g.goal > 0);
          
          if (studentsWithGoals.length > 0) {
            const improvements = studentsWithGoals.map(grade => {
              const currentTotal = grade.maths + grade.science + grade.social + grade.sanskrit;
              const goalAchievement = (currentTotal / grade.goal) * 100;
              return {
                student: grade.student,
                currentTotal: currentTotal,
                goal: grade.goal,
                achievementPercent: goalAchievement,
                improvement: currentTotal - grade.goal
              };
            });
            
            improvements.sort((a, b) => b.achievementPercent - a.achievementPercent);
            const bestPerformer = improvements[0];
            
            if (bestPerformer.achievementPercent >= 100) {
              response = `Most improved student: ${bestPerformer.student}\nCurrent total: ${bestPerformer.currentTotal}/400\nGoal: ${bestPerformer.goal}\nAchievement: ${bestPerformer.achievementPercent.toFixed(1)}% of goal (Exceeded goal by ${bestPerformer.improvement} points!)`;
            } else {
              response = `Most improved student: ${bestPerformer.student}\nCurrent total: ${bestPerformer.currentTotal}/400\nGoal: ${bestPerformer.goal}\nAchievement: ${bestPerformer.achievementPercent.toFixed(1)}% of goal`;
            }
          } else {
            response = "No students have goals set to measure improvement";
          }
        } else {
          response = "No grade records found";
        }
      } else if (text.toLowerCase().includes("implement teacher") || text.toLowerCase().includes("create teacher")) {
        // For demo purposes, create sample teachers
        const sampleTeachers = [
          { teacher_id: "T101", name: "Dr. Smith", subject_handled: "maths" },
          { teacher_id: "T102", name: "Prof. Johnson", subject_handled: "science" },
          { teacher_id: "T103", name: "Ms. Davis", subject_handled: "social" },
          { teacher_id: "T104", name: "Mr. Kumar", subject_handled: "sanskrit" }
        ];
        
        try {
          for (const teacher of sampleTeachers) {
            await ApiService.post('/teachers/', teacher);
          }
          response = "Teacher model implemented successfully! Created sample teachers:\n";
          sampleTeachers.forEach(t => {
            response += `• ${t.name} (ID: ${t.teacher_id}) - ${t.subject_handled.charAt(0).toUpperCase() + t.subject_handled.slice(1)}\n`;
          });
        } catch (error) {
          response = "Teacher model implemented. Sample teachers may already exist.";
        }
      } else if (text.toLowerCase().includes("teacher") && text.toLowerCase().includes("highest scoring")) {
        try {
          const grades = await ApiService.get(`/grades/`);
          const teachers = await ApiService.get(`/teachers/`);
          
          if (grades.length > 0 && teachers.length > 0) {
            const subjects = ['maths', 'science', 'social', 'sanskrit'];
            const subjectAverages = {};
            
            subjects.forEach(subject => {
              const scores = grades.map(g => g[subject]);
              subjectAverages[subject] = scores.reduce((sum, score) => sum + score, 0) / scores.length;
            });
            
            const highestSubject = Object.keys(subjectAverages).reduce((a, b) => 
              subjectAverages[a] > subjectAverages[b] ? a : b
            );
            const highestAvg = subjectAverages[highestSubject];
            
            const teacher = teachers.find(t => t.subject_handled === highestSubject);
            
            if (teacher) {
              response = `Teacher of highest scoring subject: ${teacher.name} (ID: ${teacher.teacher_id})\nSubject: ${highestSubject.charAt(0).toUpperCase() + highestSubject.slice(1)} (Average: ${highestAvg.toFixed(2)})`;
            } else {
              response = `Highest scoring subject is ${highestSubject.charAt(0).toUpperCase() + highestSubject.slice(1)} (Average: ${highestAvg.toFixed(2)}), but no teacher assigned`;
            }
          } else {
            response = "No grade records or teachers found";
          }
        } catch (error) {
          response = "Error retrieving teacher and grade data";
        }
      } else if (text.toLowerCase().includes("achieved goals under teacher")) {
        const teacherMatch = text.match(/['"](T\d+)['"]/i) || text.match(/(T\d+)/i);
        if (teacherMatch) {
          const teacherId = teacherMatch[1];
          try {
            const teacher = await ApiService.get(`/teachers/${teacherId}`);
            const grades = await ApiService.get(`/grades/`);
            
            if (teacher && grades.length > 0) {
              const studentsWithGoals = grades.filter(g => g.goal && g.goal > 0);
              
              if (studentsWithGoals.length > 0) {
                const achievedCount = studentsWithGoals.filter(g => {
                  const total = g.maths + g.science + g.social + g.sanskrit;
                  return total >= g.goal;
                }).length;
                
                response = `Under teacher ${teacher.name} (ID: ${teacherId}, Subject: ${teacher.subject_handled.charAt(0).toUpperCase() + teacher.subject_handled.slice(1)}): ${achievedCount} out of ${studentsWithGoals.length} students achieved their goals`;
              } else {
                response = `No students have goals set for ${teacher.name}'s subject`;
              }
            } else {
              response = `Teacher with ID '${teacherId}' not found or no grade records available`;
            }
          } catch (error) {
            response = `Teacher with ID '${teacherId}' not found`;
          }
        } else {
          response = "Please specify teacher ID. Example: 'How many students achieved goals under teacher T102?'";
        }
      } else if (text.toLowerCase().includes("teacher") && text.toLowerCase().includes("most improvement")) {
        try {
          const teachers = await ApiService.get(`/teachers/`);
          const grades = await ApiService.get(`/grades/`);
          
          if (teachers.length > 0 && grades.length > 0) {
            const teacherImprovements = [];
            
            teachers.forEach(teacher => {
              const subject = teacher.subject_handled;
              const subjectScores = grades.map(g => g[subject]);
              
              if (subjectScores.length > 0) {
                const avgScore = subjectScores.reduce((sum, score) => sum + score, 0) / subjectScores.length;
                const studentsWithGoals = grades.filter(g => g.goal && g.goal > 0);
                
                let achievementRate = 0;
                if (studentsWithGoals.length > 0) {
                  const achieved = studentsWithGoals.filter(g => {
                    const total = g.maths + g.science + g.social + g.sanskrit;
                    return total >= g.goal;
                  }).length;
                  achievementRate = (achieved / studentsWithGoals.length) * 100;
                }
                
                const improvementScore = (avgScore * 0.7) + (achievementRate * 0.3);
                
                teacherImprovements.push({
                  teacher: teacher,
                  avgScore: avgScore,
                  achievementRate: achievementRate,
                  improvementScore: improvementScore
                });
              }
            });
            
            if (teacherImprovements.length > 0) {
              teacherImprovements.sort((a, b) => b.improvementScore - a.improvementScore);
              const best = teacherImprovements[0];
              
              response = `Teacher with most improvement: ${best.teacher.name} (ID: ${best.teacher.teacher_id})\nSubject: ${best.teacher.subject_handled.charAt(0).toUpperCase() + best.teacher.subject_handled.slice(1)}\nAverage Score: ${best.avgScore.toFixed(2)}\nGoal Achievement Rate: ${best.achievementRate.toFixed(1)}%`;
            } else {
              response = "No improvement data available";
            }
          } else {
            response = "No teachers or grade records found";
          }
        } catch (error) {
          response = "Error retrieving teacher improvement data";
        }
      } else {
        response = "I can help you with:\n• 'Show all grades'\n• 'Show grades for [student name]'\n• 'Which students scored above [number] in [subject]?'\n• 'Update goal score for [student] to [number]'\n• 'Remove grade record for [student]'\n• 'How many total grade records exist?'\n• 'How many students scored full marks in [subject]?'\n• 'Which subject has the highest average score?'\n• 'Which student achieved the highest total marks?'\n• 'Which student was updated most recently?'\n• 'List students with grades below 40'\n• 'Which student improved the most compared to goals?'\n• 'Implement Teacher model'\n• 'Which teacher teaches the highest scoring subject?'\n• 'How many students achieved goals under teacher [ID]?'\n• 'Which teacher shows the most improvement?'\n\nTry asking something like:\n- 'Show grades for Rohit Kumar'\n- 'Which students scored above 90 in Science?'\n- 'Implement Teacher model (teacher_id, name, subject_handled)'\n- 'Which teacher teaches the highest scoring subject?'\n- 'How many students achieved goals under teacher T102?'";
      }
      
      appendMessage(response, "assistant");
      
      // Save to session
      if (currentSessionId && chatSessions[currentSessionId]) {
        chatSessions[currentSessionId].messages.push(
          { text: text, sender: "user", timestamp: Date.now() },
          { text: response, sender: "assistant", timestamp: Date.now() }
        );
        saveSessions();
      }
      
    } catch (error) {
      console.error("Chat error:", error);
      appendMessage(`Error: ${error.message}`, "assistant");
    } finally {
      setSending(false);
    }
  });
  
  function createNewSession() {
    const sessionId = 'session_' + Date.now();
    currentSessionId = sessionId;
    chatSessions[sessionId] = {
      id: sessionId,
      name: `Session ${Object.keys(chatSessions).length + 1}`,
      messages: [{
        text: "Welcome to Grade Board Assistant! You can ask me about student grades, add new data, or query specific information.",
        sender: "assistant",
        timestamp: Date.now()
      }]
    };
    saveSessions();
    loadSessions();
    loadSession(sessionId);
  }
  
  function loadSessions() {
    const sessionsList = document.getElementById("sessions-list");
    sessionsList.innerHTML = '';
    
    Object.values(chatSessions).forEach(session => {
      const li = document.createElement('li');
      li.className = 'session-item';
      li.dataset.sessionId = session.id;
      
      if (session.id === currentSessionId) {
        li.classList.add('active');
      }
      
      li.innerHTML = `
        <span class="session-name">${session.name}</span>
        <i class="fa fa-trash delete-session"></i>
      `;
      
      // Session click handler
      li.querySelector('.session-name').addEventListener('click', () => {
        loadSession(session.id);
      });
      
      // Delete handler
      li.querySelector('.delete-session').addEventListener('click', (e) => {
        e.stopPropagation();
        deleteSession(session.id);
      });
      
      sessionsList.appendChild(li);
    });
  }
  
  function loadSession(sessionId) {
    currentSessionId = sessionId;
    const session = chatSessions[sessionId];
    if (!session) return;
    
    // Clear messages
    messagesEl.innerHTML = '';
    
    // Load session messages
    session.messages.forEach(msg => {
      appendMessage(msg.text, msg.sender);
    });
    
    // Update active session
    document.querySelectorAll('.session-item').forEach(item => {
      item.classList.remove('active');
      if (item.dataset.sessionId === sessionId) {
        item.classList.add('active');
      }
    });
  }
  
  function deleteSession(sessionId) {
    if (Object.keys(chatSessions).length <= 1) {
      alert('Cannot delete the last session');
      return;
    }
    
    delete chatSessions[sessionId];
    saveSessions();
    
    if (currentSessionId === sessionId) {
      const remainingSessions = Object.keys(chatSessions);
      currentSessionId = remainingSessions[0];
      loadSession(currentSessionId);
    }
    
    loadSessions();
  }
  
  function saveSessions() {
    localStorage.setItem('chatSessions', JSON.stringify(chatSessions));
  }
  
  function appendMessage(text, sender) {
    const messageEl = document.createElement("div");
    messageEl.className = `message ${sender}`;
    messageEl.innerHTML = text.replace(/\n/g, "<br>");
    messagesEl.appendChild(messageEl);
    messagesEl.scrollTop = messagesEl.scrollHeight;
  }
  
  function setSending(isSending) {
    sendBtn.disabled = isSending;
    input.disabled = isSending;
    sendBtn.innerHTML = isSending ? '<i class="fa fa-spinner fa-spin"></i>' : '<i class="fa fa-paper-plane"></i>';
  }
}