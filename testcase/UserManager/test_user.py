import allure
import pytest

from base.generateId import m_id, c_id
from base.apiutil import RequestBase
from common.readyaml import get_testcase_yaml


@allure.feature(next(m_id) + '用户管理')
class TestUserManager:

    @allure.story(next(c_id) + "新增用户")
    @pytest.mark.run(order=1)
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/UserManager/addUser.yaml'))
    def test_add_user(self, base_info, testcase):
        """用户管理 - 新增用户测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "获取用户列表")
    @pytest.mark.run(order=2)
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/UserManager/getUserList.yaml'))
    def test_get_user_list(self, base_info, testcase):
        """用户管理 - 获取用户列表测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "更新用户")
    @pytest.mark.run(order=3)
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/UserManager/updateUser.yaml'))
    def test_update_user(self, base_info, testcase):
        """用户管理 - 更新用户测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "删除用户")
    @pytest.mark.run(order=4)
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/UserManager/deleteUser.yaml'))
    def test_delete_user(self, base_info, testcase):
        """用户管理 - 删除用户测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)
