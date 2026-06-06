import allure
import pytest

from base.generateId import m_id, c_id
from base.apiutil import RequestBase
from common.readyaml import get_testcase_yaml


@allure.feature(next(m_id) + '科普内容管理')
class TestPopSciContentManager:

    @allure.story(next(c_id) + "获取科普内容列表")
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/PopSciContentManager/getPopSciContentList.yaml'))
    def test_get_popsci_content_list(self, base_info, testcase):
        """科普内容管理 - 获取科普内容列表测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "删除科普内容")
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/PopSciContentManager/deletePopSciContent.yaml'))
    def test_delete_popsci_content(self, base_info, testcase):
        """科普内容管理 - 删除科普内容测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "审核科普内容")
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/PopSciContentManager/auditPopSciContent.yaml'))
    def test_audit_popsci_content(self, base_info, testcase):
        """科普内容管理 - 审核科普内容测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)
