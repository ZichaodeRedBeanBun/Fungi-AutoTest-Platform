import allure
import pytest

from base.generateId import m_id, c_id
from base.apiutil import RequestBase
from common.readyaml import get_testcase_yaml


@allure.feature(next(m_id) + '科普Banner管理')
class TestPopSciBannerManager:

    @allure.story(next(c_id) + "新增Banner")
    @pytest.mark.run(order=1)
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/PopSciBannerManager/addBanner.yaml'))
    def test_add_banner(self, base_info, testcase):
        """科普Banner管理 - 新增Banner测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "获取Banner列表")
    @pytest.mark.run(order=2)
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/PopSciBannerManager/getBannerList.yaml'))
    def test_get_banner_list(self, base_info, testcase):
        """科普Banner管理 - 获取Banner列表测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "更新Banner")
    @pytest.mark.run(order=3)
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/PopSciBannerManager/updateBanner.yaml'))
    def test_update_banner(self, base_info, testcase):
        """科普Banner管理 - 更新Banner测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "删除Banner")
    @pytest.mark.run(order=4)
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/PopSciBannerManager/deleteBanner.yaml'))
    def test_delete_banner(self, base_info, testcase):
        """科普Banner管理 - 删除Banner测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)
