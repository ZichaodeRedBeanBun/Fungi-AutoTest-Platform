import allure
import pytest

from base.generateId import m_id, c_id
from base.apiutil import RequestBase
from common.readyaml import get_testcase_yaml


@allure.feature(next(m_id) + '评论管理')
class TestCommentManager:

    @allure.story(next(c_id) + "新增科普内容评论")
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/CommentManager/addComment.yaml'))
    def test_add_comment(self, base_info, testcase):
        """评论管理 - 新增评论测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)
