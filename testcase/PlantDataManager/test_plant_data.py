import allure
import pytest

from base.generateId import m_id, c_id
from base.apiutil import RequestBase
from common.readyaml import get_testcase_yaml


@allure.feature(next(m_id) + '种植数据管理')
class TestPlantDataManager:

    @allure.story(next(c_id) + "新增种植数据")
    @pytest.mark.run(order=9)
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/PlantDataManager/addPlantData.yaml'))
    def test_add_plant_data(self, base_info, testcase):
        """种植数据管理 - 新增种植数据测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "获取种植数据列表")
    @pytest.mark.run(order=10)
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/PlantDataManager/getPlantDataList.yaml'))
    def test_get_plant_data_list(self, base_info, testcase):
        """种植数据管理 - 获取种植数据列表测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "更新种植数据")
    @pytest.mark.run(order=11)
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/PlantDataManager/updatePlantData.yaml'))
    def test_update_plant_data(self, base_info, testcase):
        """种植数据管理 - 更新种植数据测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "删除种植数据")
    @pytest.mark.run(order=12)
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/PlantDataManager/deletePlantData.yaml'))
    def test_delete_plant_data(self, base_info, testcase):
        """种植数据管理 - 删除种植数据测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)
