<template>
  <div class="space-y-6">
    <!-- 標題 -->
    <div>
      <h1 class="text-3xl font-bold text-neutral-900">管理員管理</h1>
      <p class="mt-2 text-neutral-600">管理系統管理員帳號（僅超級管理員可見）</p>
    </div>

    <!-- 添加管理員按鈕 -->
    <div class="flex justify-end">
      <Button @click="showAddAdminModal = true">
        <span class="mr-2">+</span>
        新增管理員
      </Button>
    </div>

    <!-- 管理員列表 -->
    <div v-if="loading" class="card-nordic">
      <div class="animate-pulse space-y-4">
        <div v-for="i in 5" :key="i" class="h-12 bg-neutral-200 rounded"></div>
      </div>
    </div>
    <div v-else class="card-nordic">
      <table class="min-w-full divide-y divide-neutral-200">
        <thead>
          <tr>
            <th class="px-6 py-3 text-left text-xs font-medium text-neutral-500 uppercase">姓名</th>
            <th class="px-6 py-3 text-left text-xs font-medium text-neutral-500 uppercase">Email</th>
            <th class="px-6 py-3 text-left text-xs font-medium text-neutral-500 uppercase">角色</th>
            <th class="px-6 py-3 text-left text-xs font-medium text-neutral-500 uppercase">狀態</th>
            <th class="px-6 py-3 text-left text-xs font-medium text-neutral-500 uppercase">創建時間</th>
            <th class="px-6 py-3 text-left text-xs font-medium text-neutral-500 uppercase">操作</th>
          </tr>
        </thead>
        <tbody class="divide-y divide-neutral-200">
          <tr v-for="admin in admins" :key="admin.id">
            <td class="px-6 py-4 whitespace-nowrap">
              <div class="font-medium text-neutral-900">{{ admin.name }}</div>
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-neutral-600">
              {{ admin.email }}
            </td>
            <td class="px-6 py-4 whitespace-nowrap">
              <span :class="getRoleBadgeClass(admin.role)">
                {{ getRoleText(admin.role) }}
              </span>
            </td>
            <td class="px-6 py-4 whitespace-nowrap">
              <span :class="getStatusBadgeClass(admin.is_active)">
                {{ admin.is_active ? '啟用' : '停用' }}
              </span>
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-neutral-600">
              {{ formatDate(admin.created_at) }}
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-sm">
              <Button 
                size="sm" 
                variant="outline" 
                @click="editAdmin(admin)"
                class="mr-2"
              >
                編輯
              </Button>
              <Button 
                v-if="admin.role !== 'super_admin'"
                size="sm" 
                variant="danger" 
                @click="deleteAdmin(admin)"
              >
                刪除
              </Button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- 新增/編輯管理員 Modal -->
    <Modal
      v-model="showAddAdminModal"
      :title="editingAdmin ? '編輯管理員' : '新增管理員'"
      size="md"
    >
      <div class="space-y-4">
        <div>
          <label class="block text-sm font-medium text-neutral-700 mb-2">姓名</label>
          <Input v-model="adminForm.name" placeholder="請輸入姓名" />
        </div>
        <div>
          <label class="block text-sm font-medium text-neutral-700 mb-2">Email</label>
          <Input v-model="adminForm.email" type="email" placeholder="請輸入 Email" />
        </div>
        <div v-if="!editingAdmin">
          <label class="block text-sm font-medium text-neutral-700 mb-2">密碼</label>
          <Input v-model="adminForm.password" type="password" placeholder="請輸入密碼" />
        </div>
        <div>
          <label class="block text-sm font-medium text-neutral-700 mb-2">角色</label>
          <Select 
            v-model="adminForm.role" 
            :options="roleOptions"
          />
        </div>
        <div>
          <label class="flex items-center">
            <input 
              v-model="adminForm.is_active" 
              type="checkbox" 
              class="rounded border-neutral-300"
            />
            <span class="ml-2 text-sm text-neutral-700">啟用帳號</span>
          </label>
        </div>
      </div>

      <template #footer>
        <div class="flex justify-end space-x-3">
          <Button variant="outline" @click="closeAdminModal">
            取消
          </Button>
          <Button @click="saveAdmin">
            {{ editingAdmin ? '更新' : '新增' }}
          </Button>
        </div>
      </template>
    </Modal>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import Button from '@/components/common/Button.vue'
import Input from '@/components/common/Input.vue'
import Select from '@/components/common/Select.vue'
import Modal from '@/components/common/Modal.vue'

const loading = ref(false)
const showAddAdminModal = ref(false)
const editingAdmin = ref(null)

const admins = ref([
  {
    id: 1,
    name: '超級管理員',
    email: 'super@admin.com',
    role: 'super_admin',
    is_active: true,
    created_at: '2024-01-01T00:00:00Z'
  },
  {
    id: 2,
    name: '一般管理員',
    email: 'admin@admin.com',
    role: 'admin',
    is_active: true,
    created_at: '2024-01-15T00:00:00Z'
  }
])

const adminForm = ref({
  name: '',
  email: '',
  password: '',
  role: 'admin',
  is_active: true
})

const roleOptions = [
  { value: 'admin', label: '一般管理員' },
  { value: 'super_admin', label: '超級管理員' }
]

const getRoleText = (role) => {
  return role === 'super_admin' ? '超級管理員' : '一般管理員'
}

const getRoleBadgeClass = (role) => {
  return role === 'super_admin'
    ? 'px-2 py-1 text-xs font-medium rounded-full bg-purple-100 text-purple-800'
    : 'px-2 py-1 text-xs font-medium rounded-full bg-blue-100 text-blue-800'
}

const getStatusBadgeClass = (isActive) => {
  return isActive
    ? 'px-2 py-1 text-xs font-medium rounded-full bg-green-100 text-green-800'
    : 'px-2 py-1 text-xs font-medium rounded-full bg-red-100 text-red-800'
}

const formatDate = (dateString) => {
  return new Date(dateString).toLocaleDateString('zh-TW')
}

const editAdmin = (admin) => {
  editingAdmin.value = admin
  adminForm.value = {
    name: admin.name,
    email: admin.email,
    role: admin.role,
    is_active: admin.is_active,
    password: ''
  }
  showAddAdminModal.value = true
}

const deleteAdmin = (admin) => {
  if (confirm(`確定要刪除管理員「${admin.name}」嗎？`)) {
    // TODO: 調用 API 刪除
    admins.value = admins.value.filter(a => a.id !== admin.id)
    alert('管理員已刪除')
  }
}

const saveAdmin = () => {
  // TODO: 調用 API 保存
  if (editingAdmin.value) {
    // 更新
    const index = admins.value.findIndex(a => a.id === editingAdmin.value.id)
    if (index !== -1) {
      admins.value[index] = {
        ...admins.value[index],
        ...adminForm.value
      }
    }
    alert('管理員已更新')
  } else {
    // 新增
    admins.value.push({
      id: Date.now(),
      ...adminForm.value,
      created_at: new Date().toISOString()
    })
    alert('管理員已新增')
  }
  closeAdminModal()
}

const closeAdminModal = () => {
  showAddAdminModal.value = false
  editingAdmin.value = null
  adminForm.value = {
    name: '',
    email: '',
    password: '',
    role: 'admin',
    is_active: true
  }
}
</script>
