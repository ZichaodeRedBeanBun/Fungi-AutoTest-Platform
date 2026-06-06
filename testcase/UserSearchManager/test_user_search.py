import allure
import pytest

from base.generateId import m_id, c_id
from base.apiutil import RequestBase
from common.readyaml import get_testcase_yaml


@allure.feature(next(m_id) + '用户搜索管理')
class TestUserSearchManager:

    @allure.story(next(c_id) + "获取Banner列表")
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/UserSearchManager/getBannerList.yaml'))
    def test_get_banner_list(self, base_info, testcase):
        """用户搜索管理 - 获取Banner列表测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "搜索菌种列表")
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/UserSearchManager/searchMushroomList.yaml'))
    def test_search_mushroom_list(self, base_info, testcase):
        """用户搜索管理 - 搜索菌种列表测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "获取菌种详情")
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/UserSearchManager/getMushroomDetail.yaml'))
    def test_get_mushroom_detail(self, base_info, testcase):
        """用户搜索管理 - 获取菌种详情测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "搜索科普内容列表")
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/UserSearchManager/searchPopSciContentList.yaml'))
    def test_search_popsci_content_list(self, base_info, testcase):
        """用户搜索管理 - 搜索科普内容列表测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "获取科普内容详情")
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/UserSearchManager/getPopSciContentDetail.yaml'))
    def test_get_popsci_content_detail(self, base_info, testcase):
        """用户搜索管理 - 获取科普内容详情测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)
