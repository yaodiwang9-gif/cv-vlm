#!/usr/bin/env python3
# -*- coding: utf-8 -*-

def main():
    print("VisionMate VLM 测试框架启动")
    print("等待连接真实VLM API...")
    
    test_questions = [
        "前方有什么障碍物？",
        "这个路口该怎么走？", 
        "旁边有什么商店？"
    ]
    
    for i, question in enumerate(test_questions, 1):
        print(f"测试 {i}: {question}")
        print("模拟回答: 等待真实API")
    
    print("下一步: 获取API地址:")

if __name__ == "__main__":
    main()
