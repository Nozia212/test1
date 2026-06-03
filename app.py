"""基础增删改查（CRUD）应用 - 使用 SQLite 数据库"""

import sqlite3
from typing import Optional


DB_NAME = "crud.db"


def get_connection() -> sqlite3.Connection:
    """获取数据库连接"""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """初始化数据库，创建表"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER,
            email TEXT
        )
    """)
    conn.commit()
    conn.close()


# ==================== Create ====================
def create_user(name: str, age: int, email: str) -> int:
    """创建新用户，返回用户 ID"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO users (name, age, email) VALUES (?, ?, ?)",
        (name, age, email)
    )
    conn.commit()
    user_id = cursor.lastrowid
    conn.close()
    print(f"[OK] 创建成功，用户 ID: {user_id}")
    return user_id


# ==================== Read ====================
def get_user(user_id: int) -> Optional[dict]:
    """根据 ID 查询用户"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        print(f"[OK] 查询结果: {dict(row)}")
        return dict(row)
    print("[!] 未找到该用户")
    return None


def list_users():
    """列出所有用户"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users")
    rows = cursor.fetchall()
    conn.close()
    if rows:
        print(f"\n[OK] 共有 {len(rows)} 条记录:")
        for row in rows:
            print(f"  ID={row['id']}, 姓名={row['name']}, 年龄={row['age']}, 邮箱={row['email']}")
    else:
        print("[!] 暂无数据")
    return [dict(row) for row in rows]


# ==================== Update ====================
def update_user(user_id: int, name: Optional[str] = None, age: Optional[int] = None, email: Optional[str] = None) -> bool:
    """更新用户信息"""
    updates = []
    values = []
    if name is not None:
        updates.append("name = ?")
        values.append(name)
    if age is not None:
        updates.append("age = ?")
        values.append(age)
    if email is not None:
        updates.append("email = ?")
        values.append(email)

    if not updates:
        print("[!] 没有提供任何要更新的字段")
        return False

    values.append(user_id)
    sql = f"UPDATE users SET {', '.join(updates)} WHERE id = ?"

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(sql, values)
    conn.commit()
    affected = cursor.rowcount
    conn.close()

    if affected > 0:
        print(f"[OK] 更新成功，影响 {affected} 行")
        return True
    print("[!] 未找到该用户")
    return False


# ==================== Delete ====================
def delete_user(user_id: int) -> bool:
    """删除用户"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
    conn.commit()
    affected = cursor.rowcount
    conn.close()

    if affected > 0:
        print(f"[OK] 删除成功，影响 {affected} 行")
        return True
    print("[!] 未找到该用户")
    return False


# ==================== 交互式菜单 ====================
def print_menu():
    print("\n" + "=" * 40)
    print("  基础增删改查系统 (CRUD)")
    print("=" * 40)
    print("  1. 创建用户 (Create)")
    print("  2. 查询用户 (Read)")
    print("  3. 列出全部 (List)")
    print("  4. 更新用户 (Update)")
    print("  5. 删除用户 (Delete)")
    print("  0. 退出")
    print("=" * 40)


def interactive():
    """交互式命令行"""
    init_db()
    while True:
        print_menu()
        choice = input("请选择操作 [0-5]: ").strip()

        if choice == "1":
            name = input("  姓名: ").strip()
            age = int(input("  年龄: ").strip())
            email = input("  邮箱: ").strip()
            create_user(name, age, email)

        elif choice == "2":
            user_id = int(input("  用户 ID: ").strip())
            get_user(user_id)

        elif choice == "3":
            list_users()

        elif choice == "4":
            user_id = int(input("  用户 ID: ").strip())
            name = input("  新姓名 (留空跳过): ").strip() or None
            age_str = input("  新年龄 (留空跳过): ").strip()
            age = int(age_str) if age_str else None
            email = input("  新邮箱 (留空跳过): ").strip() or None
            update_user(user_id, name, age, email)

        elif choice == "5":
            user_id = int(input("  用户 ID: ").strip())
            delete_user(user_id)

        elif choice == "0":
            print("再见!")
            break
        else:
            print("[!] 无效选项，请重试")


if __name__ == "__main__":
    interactive()
