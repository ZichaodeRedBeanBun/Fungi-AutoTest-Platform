import allure
import pytest

from base.generateId import m_id, c_id
from base.apiutil import RequestBase
from common.readyaml import get_testcase_yaml


@allure.feature(next(m_id) + '种植结果管理')
class TestPlantResultManager:

    @allure.story(next(c_id) + "新增种植结果")
    @pytest.mark.run(order=13)
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/PlantResultManager/addPlantResult.yaml'))
    def test_add_plant_result(self, base_info, testcase):
        """种植结果管理 - 新增种植结果测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "获取种植结果")
    @pytest.mark.run(order=14)
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/PlantResultManager/getPlantResult.yaml'))
    def test_get_plant_result(self, base_info, testcase):
        """种植结果管理 - 获取种植结果测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "更新种植结果")
    @pytest.mark.run(order=15)
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/PlantResultManager/updatePlantResult.yaml'))
    def test_update_plant_result(self, base_info, testcase):
        """种植结果管理 - 更新种植结果测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "删除种植结果")
    @pytest.mark.run(order=16)
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/PlantResultManager/deletePlantResult.yaml'))
    def test_delete_plant_result(self, base_info, testcase):
        """种植结果管理 - 删除种植结果测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)
