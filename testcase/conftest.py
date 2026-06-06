import pytest
import allure
from common.readyaml import get_testcase_yaml
from base.apiutil import RequestBase
from common.recordlog import logs
from common.connection import ConnectMysql


@pytest.fixture(autouse=True)
def start_test_and_end():
    logs.info('-------------接口测试开始--------------')
    yield
    logs.info('-------------接口测试结束--------------')


@pytest.fixture(scope='session', autouse=True)
@allure.story("登录")
def system_login():
    try:
        logs.info("开始执行管理员登录...")
        admin_api_info = get_testcase_yaml('./data/login_admin.yaml')
        RequestBase().specification_yaml(admin_api_info[0][0], admin_api_info[0][1])
        logs.info("管理员登录完成")
        
        logs.info("开始执行用户登录...")
        user_api_info = get_testcase_yaml('./data/login_user.yaml')
        RequestBase().specification_yaml(user_api_info[0][0], user_api_info[0][1])
        logs.info("用户登录完成")
        
        logs.info("登录前置完成，extract.yaml 已存储 adminToken 和 userToken")
    except Exception as e:
        logs.error(f'登录接口出现异常，导致后续接口无法继续运行，请检查程序！，{e}')
        import traceback
        logs.error(traceback.format_exc())
        exit()


@pytest.fixture(scope='session', autouse=True)
def datadb_init():
    """测试数据清理与后置处理"""
    pass
