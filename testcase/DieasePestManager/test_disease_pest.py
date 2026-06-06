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

    @allure.story(next(c_id) + "查询病虫害列表")
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/DieasePestManager/QueryData.yaml'))
    def test_query_disease_pest(self, base_info, testcase):
        """病虫害管理 - 查询病虫害列表测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "更新病虫害数据")
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/DieasePestManager/updataData.yaml'))
    def test_update_disease_pest(self, base_info, testcase):
        """病虫害管理 - 更新病虫害数据测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "删除病虫害数据")
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/DieasePestManager/deleteData.yaml'))
    def test_delete_disease_pest(self, base_info, testcase):
        """病虫害管理 - 删除病虫害数据测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)
