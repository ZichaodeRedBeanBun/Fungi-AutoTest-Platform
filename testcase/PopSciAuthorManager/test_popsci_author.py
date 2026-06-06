import allure
import pytest

from base.generateId import m_id, c_id
from base.apiutil import RequestBase
from common.readyaml import get_testcase_yaml


@allure.feature(next(m_id) + '科普作者管理')
class TestPopSciAuthorManager:

    @allure.story(next(c_id) + "新增科普作者")
    @pytest.mark.run(order=1)
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/PopSciAuthorManager/addPopSciAuthor.yaml'))
    def test_add_popsci_author(self, base_info, testcase):
        """科普作者管理 - 新增科普作者测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "审核科普作者")
    @pytest.mark.run(order=2)
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/PopSciAuthorManager/auditPopSciAuthor.yaml'))
    def test_audit_popsci_author(self, base_info, testcase):
        """科普作者管理 - 审核科普作者测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "获取科普作者列表")
    @pytest.mark.run(order=3)
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/PopSciAuthorManager/getPopSciAuthorList.yaml'))
    def test_get_popsci_author_list(self, base_info, testcase):
        """科普作者管理 - 获取科普作者列表测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "更新科普作者")
    @pytest.mark.run(order=4)
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/PopSciAuthorManager/updatePopSciAuthor.yaml'))
    def test_update_popsci_author(self, base_info, testcase):
        """科普作者管理 - 更新科普作者测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "删除科普作者")
    @pytest.mark.run(order=5)
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/PopSciAuthorManager/deletePopSciAuthor.yaml'))
    def test_delete_popsci_author(self, base_info, testcase):
        """科普作者管理 - 删除科普作者测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)
