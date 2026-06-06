import allure
import pytest

from base.generateId import m_id, c_id
from base.apiutil import RequestBase
from common.readyaml import get_testcase_yaml


@allure.feature(next(m_id) + '病虫害管理（单接口）')
class TestDiseasePestManager:

    @allure.story(next(c_id) + "添加病虫害数据")
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/DieasePestManager/addData.yaml'))
    def test_add_disease_pest(self, base_info, testcase):
        """病虫害管理 - 添加数据测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)
