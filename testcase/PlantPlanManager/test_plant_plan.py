import allure
import pytest

from base.generateId import m_id, c_id
from base.apiutil import RequestBase
from common.readyaml import get_testcase_yaml


@allure.feature(next(m_id) + '种植计划管理')
class TestPlantPlanManager:

    @allure.story(next(c_id) + "新增种植计划")
    @pytest.mark.run(order=1)
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/PlantPlanManager/addPlantPlan.yaml'))
    def test_add_plant_plan(self, base_info, testcase):
        """种植计划管理 - 新增种植计划测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "获取种植计划列表")
    @pytest.mark.run(order=2)
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/PlantPlanManager/getPlantPlanList.yaml'))
    def test_get_plant_plan_list(self, base_info, testcase):
        """种植计划管理 - 获取种植计划列表测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "更新种植计划")
    @pytest.mark.run(order=3)
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/PlantPlanManager/updatePlantPlan.yaml'))
    def test_update_plant_plan(self, base_info, testcase):
        """种植计划管理 - 更新种植计划测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "删除种植计划")
    @pytest.mark.run(order=4)
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/PlantPlanManager/deletePlantPlan.yaml'))
    def test_delete_plant_plan(self, base_info, testcase):
        """种植计划管理 - 删除种植计划测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)
