// 所有 API 请求都使用相对路径 /api/...
// 这样会由前端容器中的 Nginx 代理到后端服务

export const getStudents = async () => {
  const res = await fetch('/api/students');
  if (!res.ok) throw new Error('Failed to load students');
  return res.json();
};

export const createStudent = async (student) => {
  const res = await fetch('/api/students', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(student),
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    throw new Error(err.error || 'Failed to create student');
  }
  return res.json();
};

export const updateStudent = async (id, student) => {
  const res = await fetch(`/api/students/${id}`, {
    method: 'PUT',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(student),
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    throw new Error(err.error || 'Failed to update student');
  }
  return res.json();
};

export const deleteStudent = async (id) => {
  const res = await fetch(`/api/students/${id}`, { method: 'DELETE' });
  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    throw new Error(err.error || 'Failed to delete student');
  }
  return res.json();
};

// ✅ 新增：获取统计信息
export const getStats = async () => {
  const res = await fetch('/api/stats');
  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    throw new Error(err.error || 'Failed to load statistics');
  }
  return res.json();
};

