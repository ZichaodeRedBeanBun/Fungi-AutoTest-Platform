import allure
import pytest

from base.generateId import m_id, c_id
from base.apiutil import RequestBase
from common.readyaml import get_testcase_yaml


@allure.feature(next(m_id) + '种植节点管理')
class TestPlantNodeManager:

    @allure.story(next(c_id) + "新增种植节点")
    @pytest.mark.run(order=5)
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/PlantNodeManager/addPlantNode.yaml'))
    def test_add_plant_node(self, base_info, testcase):
        """种植节点管理 - 新增种植节点测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "获取种植节点列表")
    @pytest.mark.run(order=6)
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/PlantNodeManager/getPlantNodeList.yaml'))
    def test_get_plant_node_list(self, base_info, testcase):
        """种植节点管理 - 获取种植节点列表测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "更新种植节点")
    @pytest.mark.run(order=7)
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/PlantNodeManager/updatePlantNode.yaml'))
    def test_update_plant_node(self, base_info, testcase):
        """种植节点管理 - 更新种植节点测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "删除种植节点")
    @pytest.mark.run(order=8)
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/PlantNodeManager/deletePlantNode.yaml'))
    def test_delete_plant_node(self, base_info, testcase):
        """种植节点管理 - 删除种植节点测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)
