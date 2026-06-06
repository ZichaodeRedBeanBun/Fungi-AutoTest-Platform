import allure
import pytest

from base.generateId import m_id, c_id
from base.apiutil import RequestBase
from common.readyaml import get_testcase_yaml


@allure.feature(next(m_id) + '菌种数据管理')
class TestMushroomDataManager:

    @allure.story(next(c_id) + "获取菌种分类数据")
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/MushroomDataManager/categoriesData.yaml'))
    def test_get_categories_data(self, base_info, testcase):
        """菌种数据管理 - 获取菌种分类数据测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)

    @allure.story(next(c_id) + "获取全国趋势数据")
    @pytest.mark.parametrize('base_info,testcase', get_testcase_yaml('./testcase/MushroomDataManager/national-trendData.yaml'))
    def test_get_national_trend_data(self, base_info, testcase):
        """菌种数据管理 - 获取全国趋势数据测试"""
        allure.dynamic.title(testcase['case_name'])
        RequestBase().specification_yaml(base_info, testcase)
