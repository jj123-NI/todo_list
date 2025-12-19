"""
待办事项工具
作者: jj123-NI
"""

tasks = []

def add_task(task):
    """添加任务"""
    tasks.append({"name": task, "done": False})
    print(f"已添加: {task}")

def show_tasks():
    """显示所有任务"""
    if not tasks:
        print("暂无任务")
        return
    print("\n--- 待办事项 ---")
    for i, task in enumerate(tasks, 1):
        status = "✓" if task["done"] else "○"
        print(f"{i}. [{status}] {task['name']}")

def complete_task(index):
    """完成任务"""
    if 1 <= index <= len(tasks):
        tasks[index - 1]["done"] = True
        print(f"已完成: {tasks[index - 1]['name']}")
    else:
        print("无效的任务编号")

def main():
    print("=" * 30)
    print("待办事项工具")
    print("=" * 30)
    
    while True:
        print("\n1. 添加任务")
        print("2. 查看任务")
        print("3. 完成任务")
        print("4. 退出")
        
        choice = input("\n请选择: ")
        
        if choice == "1":
            task = input("输入任务: ")
            add_task(task)
        elif choice == "2":
            show_tasks()
        elif choice == "3":
            show_tasks()
            index = int(input("输入要完成的任务编号: "))
            complete_task(index)
        elif choice == "4":
            print("再见!")
            break

if __name__ == "__main__":
    main()
