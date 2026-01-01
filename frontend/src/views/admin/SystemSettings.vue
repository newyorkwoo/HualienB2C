<template>
  <div class="space-y-6">
    <!-- 標題 -->
    <div>
      <h1 class="text-3xl font-bold text-neutral-900">系統設定</h1>
      <p class="mt-2 text-neutral-600">管理系統全局設定（僅超級管理員可見）</p>
    </div>

    <!-- 網站基本設定 -->
    <div class="card-nordic">
      <h2 class="text-xl font-semibold text-neutral-900 mb-4">網站基本設定</h2>
      <div class="space-y-4">
        <div>
          <label class="block text-sm font-medium text-neutral-700 mb-2">網站名稱</label>
          <Input v-model="settings.siteName" placeholder="花蓮 B2C 平台" />
        </div>
        <div>
          <label class="block text-sm font-medium text-neutral-700 mb-2">網站描述</label>
          <Input 
            v-model="settings.siteDescription" 
            type="textarea"
            :rows="3"
            placeholder="花蓮在地商家與消費者的最佳橋樑"
          />
        </div>
        <div>
          <label class="block text-sm font-medium text-neutral-700 mb-2">聯絡 Email</label>
          <Input v-model="settings.contactEmail" type="email" placeholder="support@example.com" />
        </div>
        <div>
          <label class="block text-sm font-medium text-neutral-700 mb-2">客服電話</label>
          <Input v-model="settings.contactPhone" placeholder="03-1234567" />
        </div>
      </div>
    </div>

    <!-- 商家審核設定 -->
    <div class="card-nordic">
      <h2 class="text-xl font-semibold text-neutral-900 mb-4">商家審核設定</h2>
      <div class="space-y-4">
        <div>
          <label class="flex items-center">
            <input 
              v-model="settings.autoApproveMerchants" 
              type="checkbox" 
              class="rounded border-neutral-300"
            />
            <span class="ml-2 text-sm text-neutral-700">自動審核通過商家申請</span>
          </label>
        </div>
        <div>
          <label class="block text-sm font-medium text-neutral-700 mb-2">商家申請需要的最少資料</label>
          <div class="space-y-2">
            <label class="flex items-center">
              <input 
                v-model="settings.merchantRequirements.phone" 
                type="checkbox" 
                class="rounded border-neutral-300"
              />
              <span class="ml-2 text-sm text-neutral-700">電話</span>
            </label>
            <label class="flex items-center">
              <input 
                v-model="settings.merchantRequirements.address" 
                type="checkbox" 
                class="rounded border-neutral-300"
              />
              <span class="ml-2 text-sm text-neutral-700">地址</span>
            </label>
            <label class="flex items-center">
              <input 
                v-model="settings.merchantRequirements.businessLicense" 
                type="checkbox" 
                class="rounded border-neutral-300"
              />
              <span class="ml-2 text-sm text-neutral-700">營業執照</span>
            </label>
          </div>
        </div>
      </div>
    </div>

    <!-- 訂單設定 -->
    <div class="card-nordic">
      <h2 class="text-xl font-semibold text-neutral-900 mb-4">訂單設定</h2>
      <div class="space-y-4">
        <div>
          <label class="block text-sm font-medium text-neutral-700 mb-2">
            訂單自動取消時間（分鐘）
          </label>
          <Input 
            v-model.number="settings.orderAutoCancelMinutes" 
            type="number"
            placeholder="30"
          />
          <p class="mt-1 text-xs text-neutral-500">未付款訂單超過此時間將自動取消</p>
        </div>
        <div>
          <label class="block text-sm font-medium text-neutral-700 mb-2">
            訂單自動完成天數
          </label>
          <Input 
            v-model.number="settings.orderAutoCompleteDays" 
            type="number"
            placeholder="7"
          />
          <p class="mt-1 text-xs text-neutral-500">已發貨訂單超過此天數將自動完成</p>
        </div>
      </div>
    </div>

    <!-- 支付設定 -->
    <div class="card-nordic">
      <h2 class="text-xl font-semibold text-neutral-900 mb-4">支付設定</h2>
      <div class="space-y-4">
        <div>
          <label class="flex items-center">
            <input 
              v-model="settings.enableCreditCard" 
              type="checkbox" 
              class="rounded border-neutral-300"
            />
            <span class="ml-2 text-sm text-neutral-700">啟用信用卡支付</span>
          </label>
        </div>
        <div>
          <label class="flex items-center">
            <input 
              v-model="settings.enableLinePay" 
              type="checkbox" 
              class="rounded border-neutral-300"
            />
            <span class="ml-2 text-sm text-neutral-700">啟用 LINE Pay</span>
          </label>
        </div>
        <div>
          <label class="flex items-center">
            <input 
              v-model="settings.enableCashOnDelivery" 
              type="checkbox" 
              class="rounded border-neutral-300"
            />
            <span class="ml-2 text-sm text-neutral-700">啟用貨到付款</span>
          </label>
        </div>
      </div>
    </div>

    <!-- 保存按鈕 -->
    <div class="flex justify-end space-x-3">
      <Button variant="outline" @click="resetSettings">
        重置
      </Button>
      <Button @click="saveSettings">
        保存設定
      </Button>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import Button from '@/components/common/Button.vue'
import Input from '@/components/common/Input.vue'

const settings = ref({
  siteName: '花蓮 B2C 平台',
  siteDescription: '花蓮在地商家與消費者的最佳橋樑',
  contactEmail: 'support@hualien-b2c.com',
  contactPhone: '03-1234567',
  autoApproveMerchants: false,
  merchantRequirements: {
    phone: true,
    address: true,
    businessLicense: false
  },
  orderAutoCancelMinutes: 30,
  orderAutoCompleteDays: 7,
  enableCreditCard: true,
  enableLinePay: true,
  enableCashOnDelivery: true
})

const saveSettings = () => {
  // TODO: 調用 API 保存設定
  alert('設定已保存')
}

const resetSettings = () => {
  if (confirm('確定要重置所有設定嗎？')) {
    // TODO: 從 API 重新加載設定
    alert('設定已重置')
  }
}
</script>
