#!/usr/bin/env python3
# -*- coding: utf-8 -*-

class TestScenarios:
    @staticmethod
    def get_all_scenarios():
        return [{
            "category": "test", 
            "name": "test", 
            "image": "test.jpg", 
            "questions": ["test?"], 
            "expected_keywords": ["test"]
        }]
