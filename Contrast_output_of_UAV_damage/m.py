# 示例任务数据
# tasks = []
# for i in range(1, 31):
#     position = generate_random_position()
#     energy_required = random.randint(5, 20)
#     value = random.randint(50, 500)
#     tasks.append(Task(id=i, position=position, required_energy=energy_required, value=value))
# uavs = []
# for i in range(1, 5):
#     position = (50, 0)
#     uavs.append(UAV(id=i, position=position, remaining_energy=2000, working=True, speed=5, fuel_consumption=2))
#
# # 进行任务预规划和无人机分配
# results = plan_tasks_and_uavs(tasks, uavs)
#
# # 输出每个无人机分配的任务簇和最佳任务序列
# for result in results:
#     uav_id = result['uav_id']
#     cluster_id = result['cluster_id']
#     assigned_tasks = result['assigned_tasks']
#     best_tasks = result['best_sequence']
#     best_energy_cost = result['best_energy_cost']
#
#     print(f"UAV {uav_id} 分配的任务群ID {cluster_id}:")
#     print("  分配的任务:", [task['task_id'] for task in assigned_tasks])
#
#     if isinstance(best_tasks, list):
#         print("  最佳任务序列:", [task['task_id'] for task in best_tasks])
#         print(f"  最佳任务序列消耗能量: {best_energy_cost}")
#     else:
#         print("  最佳任务序列:", best_tasks)