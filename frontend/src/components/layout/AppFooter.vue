<script setup>
const currentYear = new Date().getFullYear()
</script>

<template>
  <footer class="bg-neutral-50 border-t border-neutral-200 mt-16">
    <div class="container-nordic py-12">
      <div class="grid grid-cols-1 md:grid-cols-4 gap-8">
        <!-- About -->
        <div>
          <h3 class="text-lg font-semibold text-neutral-900 mb-4">關於我們</h3>
          <p class="text-neutral-600 text-sm leading-relaxed">
            花蓮商家網致力於連結在地商家與遊客，提供最便利的購物與導航體驗。
          </p>
        </div>

        <!-- Quick Links -->
        <div>
          <h3 class="text-lg font-semibold text-neutral-900 mb-4">快速連結</h3>
          <ul class="space-y-2">
            <li>
              <router-link to="/merchants" class="text-neutral-600 hover:text-primary-600 text-sm transition-colors">
                探索商家
              </router-link>
            </li>
            <li>
              <router-link to="/about" class="text-neutral-600 hover:text-primary-600 text-sm transition-colors">
                關於我們
              </router-link>
            </li>
            <li>
              <router-link to="/contact" class="text-neutral-600 hover:text-primary-600 text-sm transition-colors">
                聯絡我們
              </router-link>
            </li>
          </ul>
        </div>

        <!-- For Merchants -->
        <div>
          <h3 class="text-lg font-semibold text-neutral-900 mb-4">商家服務</h3>
          <ul class="space-y-2">
            <li>
              <router-link to="/merchant/register" class="text-neutral-600 hover:text-primary-600 text-sm transition-colors">
                商家入駐
              </router-link>
            </li>
            <li>
              <router-link to="/merchant/pricing" class="text-neutral-600 hover:text-primary-600 text-sm transition-colors">
                方案介紹
              </router-link>
            </li>
            <li>
              <router-link to="/merchant/help" class="text-neutral-600 hover:text-primary-600 text-sm transition-colors">
                商家幫助
              </router-link>
            </li>
          </ul>
        </div>

        <!-- Contact -->
        <div>
          <h3 class="text-lg font-semibold text-neutral-900 mb-4">聯絡資訊</h3>
          <ul class="space-y-2 text-sm text-neutral-600">
            <li>📧 contact@hualien-merchants.com</li>
            <li>📞 03-1234-5678</li>
            <li>📍 花蓮縣花蓮市中正路123號</li>
          </ul>
        </div>
      </div>

      <div class="border-t border-neutral-200 mt-8 pt-8">
        <div class="flex flex-col md:flex-row justify-between items-center space-y-4 md:space-y-0">
          <p class="text-sm text-neutral-500">
            © {{ currentYear }} 花蓮商家網. All rights reserved.
          </p>
          <div class="flex space-x-6 text-sm text-neutral-500">
            <router-link to="/privacy" class="hover:text-primary-600 transition-colors">
              隱私權政策
            </router-link>
            <router-link to="/terms" class="hover:text-primary-600 transition-colors">
              服務條款
            </router-link>
          </div>
        </div>
      </div>
    </div>
  </footer>
</template>
