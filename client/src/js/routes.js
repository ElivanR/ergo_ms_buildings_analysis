export default [
    {
      path: '/building-analysis',
      name: 'BuildingAnalysis',
      component: () => import('../components/BuildingAnalysis.vue'),
      meta: {
        title: 'Анализ зданий',
        requiresAuth: true
      }
    }
  ]
  