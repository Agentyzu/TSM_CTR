# -*- coding: utf-8 -*-
"""
@Time ： 2024-06
@Auth ： peng tian
@File ：main.py
@IDE ：PyCharm
"""
import random
from task import Task
from uav import UAV
from preplanning import plan_tasks_and_uavs
from visual import VisualSimulator  # 导入VisualSimulator类
import numpy as np
from only import plan_tasks
def generate_random_position():
    return [random.randint(5, 95), random.randint(5, 95)]
def calculate_utility(uav, tasks):
    total_value = 0
    total_energy_cost = 0
    total_distance = 0

    previous_position = (50, 0)  # 初始位置

    for task_id in uav.completed_tasks:
        task = next((t for t in tasks if t.id == task_id), None)
        if task:
            distance = np.linalg.norm(np.array(previous_position) - np.array(task.position))
            total_distance += distance
            total_value += task.value
            total_energy_cost += task.required_energy
            previous_position = task.position

    # 计算返回起点的距离
    return_distance = np.linalg.norm(np.array(previous_position) - np.array((50, 0)))
    total_distance += return_distance

    fuel_cost = total_distance * uav.fuel_consumption
    utility = total_value - fuel_cost - total_energy_cost

    return utility, total_distance, fuel_cost

def main():

    tasks = [
        Task(id=1, position=[89, 26], required_energy=45, completed=False, value=100),
        Task(id=2, position=[15, 45], required_energy=45, completed=False, value=100),
        Task(id=3, position=[13, 69], required_energy=45, completed=False, value=100),
        Task(id=4, position=[92, 64], required_energy=45, completed=False, value=100),
        Task(id=5, position=[89, 86], required_energy=45, completed=False, value=100),
        Task(id=6, position=[8, 25], required_energy=45, completed=False, value=100),
        Task(id=7, position=[9, 6], required_energy=45, completed=False, value=100),
        Task(id=8, position=[18, 26], required_energy=45, completed=False, value=100),
        Task(id=9, position=[31, 33], required_energy=45, completed=False, value=100),
        Task(id=45, position=[78, 16], required_energy=45, completed=False, value=100),
        Task(id=11, position=[22, 76], required_energy=45, completed=False, value=100),
        Task(id=12, position=[60, 45], required_energy=45, completed=False, value=100),
        Task(id=13, position=[31, 80], required_energy=45, completed=False, value=100),
        Task(id=14, position=[67, 65], required_energy=45, completed=False, value=100),
        Task(id=15, position=[13, 18], required_energy=45, completed=False, value=100),
        Task(id=16, position=[45, 74], required_energy=45, completed=False, value=100),
        Task(id=17, position=[86, 77], required_energy=45, completed=False, value=100),
        Task(id=18, position=[94, 67], required_energy=45, completed=False, value=100),
        Task(id=19, position=[23, 18], required_energy=45, completed=False, value=100),
        Task(id=20, position=[36, 51], required_energy=45, completed=False, value=100),
        Task(id=21, position=[95, 90], required_energy=45, completed=False, value=100),
        Task(id=22, position=[11, 75], required_energy=45, completed=False, value=100),
        Task(id=23, position=[86, 12], required_energy=45, completed=False, value=100),
        Task(id=24, position=[86, 67], required_energy=45, completed=False, value=100),
        Task(id=25, position=[70, 13], required_energy=45, completed=False, value=100),
        Task(id=26, position=[87, 17], required_energy=45, completed=False, value=100)
     ]

    uavs = [
        UAV(id=1, position=(50, 0), remaining_energy=1000, working=True, speed=2, fuel_consumption=1),
        UAV(id=2, position=(50, 0), remaining_energy=1000, working=True, speed=2, fuel_consumption=1),
        UAV(id=3, position=(50, 0), remaining_energy=1000, working=True, speed=2, fuel_consumption=1),
        UAV(id=4, position=(50, 0), remaining_energy=1000, working=True, speed=2, fuel_consumption=1),
        UAV(id=5, position=(50, 0), remaining_energy=1000, working=True, speed=2, fuel_consumption=1)
    ]
    task_allocation = {
        1: [25, 10, 23, 26, 1],
        2: [9, 8, 19, 2, 7, 15, 6],
        3: [12, 14, 20],
        4: [16, 13, 11, 22, 3],
        5: [4, 18, 24, 17, 5, 21],
    }

    results = plan_tasks(tasks, uavs, task_allocation)

    # 设置重分配的时间步长
    reallocate_time = 50

    # 创建仿真器并运行仿真
    destroyed_uav_schedule = {
        7: 3,  # 在时间步长8时损毁无人机3
        # 可以添加更多时间步长和无人机ID
    }

    visual_simulator = VisualSimulator(uavs, tasks, results, simulation_steps=100, reallocate_time=reallocate_time,
                                       destroyed_uav_schedule=destroyed_uav_schedule)

    visual_simulator.run_simulation()
    total_system_utility = 0  # 初始化系统总效用
# #     # 输出每个无人机完成的任务列表
#     for uav in uavs:
#         print(f"UAV {uav.id} 整个过程中完成的任务: {uav.completed_tasks}")
#         if uav.completed_tasks:
#             # 按时间顺序构建任务序列，插入起点和重分配位置
#             task_positions = [uav.position]
#             for task_id in uav.completed_tasks:
#                 task_positions.append(tasks[task_id - 1].position)  # 任务位置
#                 if task_id == uav.completed_tasks[-1]:
#                     task_positions.append((50, 0))  # 重分配位置
#
#             # 计算飞行路径长度
#             flight_distance = sum(np.linalg.norm(np.array(task_positions[i]) - np.array(task_positions[i + 1]))
#                                   for i in range(len(task_positions) - 1))
#
#             # 计算效用
#             total_value = sum(tasks[task_id - 1].value for task_id in uav.completed_tasks)
#             total_energy_consumption = sum(tasks[task_id - 1].required_energy for task_id in uav.completed_tasks)
#             utility = total_value - flight_distance * uav.fuel_consumption - total_energy_consumption
#
#             print(f"无人机 {uav.id} 整个过程中的效用为: {utility:.2f}")
#         else:
#             # 如果没有完成任何任务，仍然有飞行消耗
#             flight_distance = np.linalg.norm(np.array(uav.position) - np.array((50, 0)))
#             utility = -flight_distance * uav.fuel_consumption
#
#             print(f"无人机 {uav.id} 整个过程中的效用为: {utility:.2f}")
#         total_system_utility += utility  # 累加每个无人机的效用到系统总效用
#     # 输出系统总效用
#     print(f"整个系统的总效用为: {total_system_utility:.2f}")
    total_system_utility = 0
    for uav in uavs:
        print(f"UAV {uav.id} 整个过程中完成的任务: {uav.completed_tasks}")
        utility, total_distance, fuel_cost = calculate_utility(uav, tasks)
        print(f"UAV {uav.id} 的效用: {utility}")
        print(f"UAV {uav.id} 的总飞行距离: {total_distance}")
        print(f"UAV {uav.id} 的总燃料消耗: {fuel_cost}")
        total_system_utility += utility

    print(f"系统总效用: {total_system_utility}")
if __name__ == "__main__":
    main()


