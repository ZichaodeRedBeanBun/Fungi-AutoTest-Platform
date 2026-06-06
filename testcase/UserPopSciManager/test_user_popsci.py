import allure
import pytest

from base.generateId import m_id, c_id
from base.apiutil import RequestBase
from common.readyaml import get_testcase_yaml


@allure.feature(next(m_id) + '用户科普管理')
class TestUserPopSciManager:

    @allure.story(next(c_id) + "获取推荐文章")
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/UserPopSciManager/getRecommendedArticles.yaml'))
    def test_get_recommended_articles(self, base_info, testcase):
        """用户科普管理 - 获取推荐文章测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "获取推荐视频")
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/UserPopSciManager/getRecommendedVideos.yaml'))
    def test_get_recommended_videos(self, base_info, testcase):
        """用户科普管理 - 获取推荐视频测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "获取用户内容列表")
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/UserPopSciManager/getUserContentList.yaml'))
    def test_get_user_content_list(self, base_info, testcase):
        """用户科普管理 - 获取用户内容列表测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "点赞内容")
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/UserPopSciManager/praiseContent.yaml'))
    def test_praise_content(self, base_info, testcase):
        """用户科普管理 - 点赞内容测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "取消点赞")
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/UserPopSciManager/cancelPraise.yaml'))
    def test_cancel_praise(self, base_info, testcase):
        """用户科普管理 - 取消点赞测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)
