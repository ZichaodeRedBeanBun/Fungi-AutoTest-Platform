import allure
import pytest

from base.generateId import m_id, c_id
from base.apiutil import RequestBase
from common.readyaml import get_testcase_yaml


@allure.feature(next(m_id) + '菌种管理')
class TestMushroomManager:

    @allure.story(next(c_id) + "新增菌种")
    @pytest.mark.run(order=1)
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/MushroomManager/addMushroom.yaml'))
    def test_add_mushroom(self, base_info, testcase):
        """菌种管理 - 新增菌种测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "获取菌种列表")
    @pytest.mark.run(order=2)
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/MushroomManager/getMushroomList.yaml'))
    def test_get_mushroom_list(self, base_info, testcase):
        """菌种管理 - 获取菌种列表测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "更新菌种")
    @pytest.mark.run(order=3)
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/MushroomManager/updateMushroom.yaml'))
    def test_update_mushroom(self, base_info, testcase):
        """菌种管理 - 更新菌种测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "删除菌种")
    @pytest.mark.run(order=4)
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/MushroomManager/deleteMushroom.yaml'))
    def test_delete_mushroom(self, base_info, testcase):
        """菌种管理 - 删除菌种测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)
