<script setup>
import { ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import Button from '@/components/common/Button.vue'

const route = useRoute()
const router = useRouter()

const order = ref({
  id: '20240129001',
  date: '2024-01-29 14:30',
  status: 'shipping',
  
  // 商家資訊
  merchant: {
    id: 1,
    name: '花蓮美食小舖',
    phone: '03-1234567'
  },
  
  // 商品資訊
  items: [
    {
      id: 1,
      name: '花蓮麻糬禮盒',
      image: 'https://via.placeholder.com/100x100',
      quantity: 2,
      price: 350
    },
    {
      id: 2,
      name: '小米酒精選組',
      image: 'https://via.placeholder.com/100x100',
      quantity: 1,
      price: 680
    }
  ],
  
  // 金額資訊
  subtotal: 1380,
  shippingFee: 0,
  discount: 0,
  total: 1380,
  
  // 收件人資訊
  receiver: {
    name: '王小明',
    phone: '0912-345678',
    email: 'user@example.com',
    address: '花蓮縣花蓮市中正路100號'
  },
  
  // 配送資訊
  shippingMethod: '宅配到府',
  shippingNumber: 'SF1234567890',
  
  // 付款資訊
  paymentMethod: '信用卡',
  paymentStatus: 'paid',
  
  // 訂單備註
  note: '請在下午送達',
  
  // 訂單狀態歷史
  timeline: [
    {
      status: 'completed',
      title: '訂單已建立',
      time: '2024-01-29 14:30',
      description: '您的訂單已成功建立'
    },
    {
      status: 'completed',
      title: '付款完成',
      time: '2024-01-29 14:31',
      description: '已收到您的付款'
    },
    {
      status: 'completed',
      title: '商家已接單',
      time: '2024-01-29 15:00',
      description: '商家開始處理您的訂單'
    },
    {
      status: 'completed',
      title: '商品已出貨',
      time: '2024-01-29 18:00',
      description: '商品已交付物流配送'
    },
    {
      status: 'current',
      title: '配送中',
      time: '2024-01-30 09:00',
      description: '商品正在配送途中'
    },
    {
      status: 'pending',
      title: '待收貨',
      time: '',
      description: '預計 1-2 天送達'
    }
  ]
})

const getStatusColor = (status) => {
  const colors = {
    'pending': 'bg-yellow-100 text-yellow-800',
    'processing': 'bg-blue-100 text-blue-800',
    'shipping': 'bg-purple-100 text-purple-800',
    'completed': 'bg-green-100 text-green-800',
    'cancelled': 'bg-red-100 text-red-800'
  }
  return colors[status] || 'bg-neutral-100 text-neutral-800'
}

const getStatusText = (status) => {
  const texts = {
    'pending': '待處理',
    'processing': '處理中',
    'shipping': '配送中',
    'completed': '已完成',
    'cancelled': '已取消'
  }
  return texts[status] || status
}

const cancelOrder = () => {
  if (confirm(`確定要取消訂單 ${order.value.id} 嗎？`)) {
    order.value.status = 'cancelled'
  }
}

const contactMerchant = () => {
  alert(`撥打商家電話：${order.value.merchant.phone}`)
}

const trackShipping = () => {
  alert(`物流單號：${order.value.shippingNumber}\n追蹤功能開發中...`)
}
</script>

<template>
  <div class="space-y-6">
    <!-- 返回按鈕 -->
    <Button variant="outline" @click="router.back()">
      <svg class="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7" />
      </svg>
      返回訂單列表
    </Button>

    <!-- 訂單標題 -->
    <div class="card-nordic">
      <div class="flex items-center justify-between">
        <div>
          <h1 class="text-2xl font-bold text-neutral-900">訂單詳情</h1>
          <p class="text-neutral-600 mt-1">訂單編號：{{ order.id }}</p>
        </div>
        <span :class="['px-4 py-2 text-sm font-medium rounded-full', getStatusColor(order.status)]">
          {{ getStatusText(order.status) }}
        </span>
      </div>
    </div>

    <!-- 訂單狀態時間軸 -->
    <div class="card-nordic">
      <h2 class="text-xl font-bold text-neutral-900 mb-6">訂單狀態</h2>
      <div class="relative">
        <div class="absolute left-4 top-0 bottom-0 w-0.5 bg-neutral-200"></div>
        <div class="space-y-6">
          <div
            v-for="(item, index) in order.timeline"
            :key="index"
            class="relative pl-12"
          >
            <div
              :class="[
                'absolute left-0 w-8 h-8 rounded-full flex items-center justify-center',
                item.status === 'completed' ? 'bg-green-600' :
                item.status === 'current' ? 'bg-sage-600 ring-4 ring-sage-100' :
                'bg-neutral-300'
              ]"
            >
              <svg
                v-if="item.status === 'completed'"
                class="w-5 h-5 text-white"
                fill="currentColor"
                viewBox="0 0 20 20"
              >
                <path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd" />
              </svg>
              <div
                v-else-if="item.status === 'current'"
                class="w-3 h-3 bg-white rounded-full"
              ></div>
            </div>
            <div>
              <p :class="['font-semibold', item.status === 'pending' ? 'text-neutral-500' : 'text-neutral-900']">
                {{ item.title }}
              </p>
              <p class="text-sm text-neutral-600 mt-1">{{ item.description }}</p>
              <p v-if="item.time" class="text-sm text-neutral-500 mt-1">{{ item.time }}</p>
            </div>
          </div>
        </div>
      </div>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
      <!-- 左側內容 -->
      <div class="lg:col-span-2 space-y-6">
        <!-- 商品清單 -->
        <div class="card-nordic">
          <div class="flex items-center justify-between mb-4">
            <h2 class="text-xl font-bold text-neutral-900">訂單商品</h2>
            <button
              @click="router.push(`/merchant/${order.merchant.id}`)"
              class="flex items-center text-sage-600 hover:text-sage-700 transition-colors text-sm font-medium"
            >
              <svg class="w-5 h-5 mr-1" fill="currentColor" viewBox="0 0 20 20">
                <path fill-rule="evenodd" d="M10 2a4 4 0 00-4 4v1H5a1 1 0 00-.994.89l-1 9A1 1 0 004 18h12a1 1 0 00.994-1.11l-1-9A1 1 0 0015 7h-1V6a4 4 0 00-4-4zm2 5V6a2 2 0 10-4 0v1h4zm-6 3a1 1 0 112 0 1 1 0 01-2 0zm7-1a1 1 0 100 2 1 1 0 000-2z" clip-rule="evenodd" />
              </svg>
              {{ order.merchant.name }}
            </button>
          </div>
          <div class="space-y-3">
            <div
              v-for="item in order.items"
              :key="item.id"
              class="flex items-start space-x-4 pb-4 border-b border-neutral-100 last:border-0"
            >
              <img :src="item.image" :alt="item.name" class="w-20 h-20 rounded-lg object-cover flex-shrink-0" />
              <div class="flex-1">
                <h3 class="font-semibold text-neutral-900">{{ item.name }}</h3>
                <p class="text-sm text-neutral-600 mt-1">數量：{{ item.quantity }}</p>
              </div>
              <div class="text-right">
                <p class="text-sm text-neutral-600">NT$ {{ item.price }}</p>
                <p class="font-bold text-terra-600 mt-1">NT$ {{ item.price * item.quantity }}</p>
              </div>
            </div>
          </div>
        </div>

        <!-- 收件人資訊 -->
        <div class="card-nordic">
          <h2 class="text-xl font-bold text-neutral-900 mb-4">收件人資訊</h2>
          <div class="space-y-3">
            <div class="flex items-start">
              <svg class="w-5 h-5 text-sage-600 mr-3 mt-0.5 flex-shrink-0" fill="currentColor" viewBox="0 0 20 20">
                <path fill-rule="evenodd" d="M10 9a3 3 0 100-6 3 3 0 000 6zm-7 9a7 7 0 1114 0H3z" clip-rule="evenodd" />
              </svg>
              <div>
                <p class="text-sm text-neutral-600">收件人</p>
                <p class="font-semibold text-neutral-900">{{ order.receiver.name }}</p>
              </div>
            </div>
            <div class="flex items-start">
              <svg class="w-5 h-5 text-sage-600 mr-3 mt-0.5 flex-shrink-0" fill="currentColor" viewBox="0 0 20 20">
                <path d="M2 3a1 1 0 011-1h2.153a1 1 0 01.986.836l.74 4.435a1 1 0 01-.54 1.06l-1.548.773a11.037 11.037 0 006.105 6.105l.774-1.548a1 1 0 011.059-.54l4.435.74a1 1 0 01.836.986V17a1 1 0 01-1 1h-2C7.82 18 2 12.18 2 5V3z" />
              </svg>
              <div>
                <p class="text-sm text-neutral-600">聯絡電話</p>
                <p class="font-semibold text-neutral-900">{{ order.receiver.phone }}</p>
              </div>
            </div>
            <div class="flex items-start">
              <svg class="w-5 h-5 text-sage-600 mr-3 mt-0.5 flex-shrink-0" fill="currentColor" viewBox="0 0 20 20">
                <path fill-rule="evenodd" d="M5.05 4.05a7 7 0 119.9 9.9L10 18.9l-4.95-4.95a7 7 0 010-9.9zM10 11a2 2 0 100-4 2 2 0 000 4z" clip-rule="evenodd" />
              </svg>
              <div>
                <p class="text-sm text-neutral-600">配送地址</p>
                <p class="font-semibold text-neutral-900">{{ order.receiver.address }}</p>
              </div>
            </div>
          </div>
        </div>

        <!-- 配送資訊 -->
        <div class="card-nordic">
          <h2 class="text-xl font-bold text-neutral-900 mb-4">配送資訊</h2>
          <div class="space-y-3">
            <div class="flex justify-between">
              <span class="text-neutral-700">配送方式</span>
              <span class="font-semibold text-neutral-900">{{ order.shippingMethod }}</span>
            </div>
            <div class="flex justify-between">
              <span class="text-neutral-700">物流單號</span>
              <button
                @click="trackShipping"
                class="font-semibold text-sage-600 hover:text-sage-700 transition-colors"
              >
                {{ order.shippingNumber }} →
              </button>
            </div>
          </div>
        </div>

        <!-- 訂單備註 -->
        <div v-if="order.note" class="card-nordic bg-yellow-50">
          <h2 class="text-lg font-bold text-neutral-900 mb-2">訂單備註</h2>
          <p class="text-neutral-700">{{ order.note }}</p>
        </div>
      </div>

      <!-- 右側內容 -->
      <div class="lg:col-span-1 space-y-6">
        <!-- 訂單金額 -->
        <div class="card-nordic sticky top-6">
          <h2 class="text-xl font-bold text-neutral-900 mb-4">訂單金額</h2>
          <div class="space-y-3">
            <div class="flex justify-between text-neutral-700">
              <span>商品小計</span>
              <span>NT$ {{ order.subtotal }}</span>
            </div>
            <div class="flex justify-between text-neutral-700">
              <span>運費</span>
              <span>{{ order.shippingFee === 0 ? '免運費' : `NT$ ${order.shippingFee}` }}</span>
            </div>
            <div v-if="order.discount > 0" class="flex justify-between text-green-600">
              <span>優惠折扣</span>
              <span>-NT$ {{ order.discount }}</span>
            </div>
            <div class="border-t border-neutral-200 pt-3 flex justify-between items-baseline">
              <span class="text-lg font-semibold text-neutral-900">訂單總額</span>
              <span class="text-2xl font-bold text-terra-600">NT$ {{ order.total }}</span>
            </div>
          </div>

          <div class="mt-4 pt-4 border-t border-neutral-200 text-sm">
            <div class="flex justify-between mb-2">
              <span class="text-neutral-600">付款方式</span>
              <span class="font-semibold text-neutral-900">{{ order.paymentMethod }}</span>
            </div>
            <div class="flex justify-between">
              <span class="text-neutral-600">付款狀態</span>
              <span class="text-green-600 font-semibold">已付款</span>
            </div>
          </div>
        </div>

        <!-- 操作按鈕 -->
        <div class="card-nordic space-y-3">
          <Button
            v-if="order.status === 'shipping'"
            variant="primary"
            class="w-full"
            @click="trackShipping"
          >
            追蹤物流
          </Button>
          <Button
            variant="outline"
            class="w-full"
            @click="contactMerchant"
          >
            聯絡商家
          </Button>
          <Button
            v-if="order.status === 'pending' || order.status === 'processing'"
            variant="danger"
            class="w-full"
            @click="cancelOrder"
          >
            取消訂單
          </Button>
        </div>
      </div>
    </div>
  </div>
</template>
