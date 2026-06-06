# -*- coding: utf-8 -*-
"""
组合测试生成器 - 用于生成字段排列组合的测试用例
"""
import yaml
from typing import List, Dict, Any


class CombinationGenerator:
    """组合测试生成器"""
    
    def __init__(self, yaml_file: str):
        """
        初始化
        :param yaml_file: 组合测试 YAML 文件路径
        """
        with open(yaml_file, 'r', encoding='utf-8') as f:
            self.data = yaml.safe_load(f)
    
    def get_scenario(self, scenario_name: str) -> Dict[str, Any]:
        """
        获取指定场景
        :param scenario_name: 场景名称
        :return: 场景数据
        """
        for scenario in self.data.get('scenarios', []):
            if scenario.get('name') == scenario_name:
                return scenario
        return {}
    
    def get_all_scenarios(self) -> List[Dict[str, Any]]:
        """
        获取所有场景
        :return: 场景列表
        """
        return self.data.get('scenarios', [])
    
    def generate_test_cases(self, scenario_names: List[str] = None) -> List[Dict[str, Any]]:
        """
        生成测试用例
        :param scenario_names: 要生成的场景名称列表，如果为 None 则生成所有
        :return: 测试用例列表
        """
        test_cases = []
        
        scenarios = self.get_all_scenarios()
        if scenario_names:
            scenarios = [s for s in scenarios if s.get('name') in scenario_names]
        
        for scenario in scenarios:
            test_case = {
                'case_name': scenario.get('name'),
                'json': self._build_request_json(scenario.get('combine', {})),
                'validation': self._build_validation(scenario.get('expected', {}))
            }
            test_cases.append(test_case)
        
        return test_cases
    
    def _build_request_json(self, combine: Dict[str, Any]) -> Dict[str, Any]:
        """
        构建请求 JSON
        :param combine: 组合数据
        :return: 请求 JSON
        """
        request_json = {}
        
        for key, value in combine.items():
            if value is not None:  # ~ 在 YAML 中是 None，表示不提供该字段
                if key == 'consignee_info' and isinstance(value, dict):
                    # 收货人信息需要转成字符串
                    request_json[key] = str(value).replace("'", '"')
                else:
                    request_json[key] = value
        
        return request_json
    
    def _build_validation(self, expected: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        构建断言
        :param expected: 预期结果
        :return: 断言列表
        """
        validations = []
        
        # message 相等断言
        if 'message' in expected:
            validations.append({'eq': {'message': expected['message']}})
        
        # message 包含断言
        if 'message_contains' in expected:
            validations.append({'contains': {'message': expected['message_contains']}})
        
        # error_code 相等断言
        if 'error_code' in expected:
            validations.append({'eq': {'error_code': expected['error_code']}})
        
        # error_code 不相等断言
        if 'error_code_ne' in expected:
            validations.append({'ne': {'error_code': expected['error_code_ne']}})
        
        return validations
    
    def generate_parametrize_data(self) -> List[tuple]:
        """
        生成 pytest.mark.parametrize 需要的数据
        :return: [(base_info, testcase), ...]
        """
        base_info = {
            'api_name': '提交订单',
            'url': '/coupApply/cms/placeAnOrder',
            'method': 'post',
            'header': {
                'Content-Type': 'application/json;charset=UTF-8'
            }
        }
        
        test_cases = self.generate_test_cases()
        
        return [(base_info, tc) for tc in test_cases]


# 使用示例
if __name__ == '__main__':
    generator = CombinationGenerator('./testcase/ProductManager/commitOrder_combinations.yaml')
    
    # 获取所有场景
    scenarios = generator.get_all_scenarios()
    print(f"共有 {len(scenarios)} 个测试场景")
    
    # 生成测试用例
    test_cases = generator.generate_test_cases()
    print(f"生成了 {len(test_cases)} 个测试用例")
    
    # 打印第一个用例
    if test_cases:
        print("\n第一个测试用例:")
        print(f"用例名称：{test_cases[0]['case_name']}")
        print(f"请求参数：{test_cases[0]['json']}")
        print(f"断言验证：{test_cases[0]['validation']}")
