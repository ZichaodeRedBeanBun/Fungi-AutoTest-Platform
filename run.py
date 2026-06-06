import shutil
import pytest
import os
import webbrowser
from conf.setting import REPORT_TYPE
import sys

if __name__ == '__main__':
    # 支持命令行参数控制是否生成报告
    if len(sys.argv) > 1 and sys.argv[1] == '--no-report':
        # 不生成报告模式
        print("🚫 不生成报告模式 - 仅运行测试")
        pytest.main(['-vs', './testcase', 
                     '--ignore=./testcase/Business interface',
                     '--ignore=./testcase/Single interface',
                     '--ignore=./testcase/ProductManager'])
    
    elif REPORT_TYPE == 'none':
        # 配置文件中设置 REPORT_TYPE = 'none' 也不生成报告
        print("⚙️ 已配置为不生成报告模式")
        pytest.main(['-vs', './testcase',
                     '--ignore=./testcase/Business interface',
                     '--ignore=./testcase/Single interface',
                     '--ignore=./testcase/ProductManager'])
    
    elif REPORT_TYPE == 'allure':
        pytest.main(
            ['-s', '-v', '--alluredir=./report/temp', './testcase', '--clean-alluredir',
             '--junitxml=./report/results.xml',
             '--ignore=./testcase/Business interface',
             '--ignore=./testcase/Single interface',
             '--ignore=./testcase/ProductManager'])

        shutil.copy('./environment.xml', './report/temp')
        os.system(f'allure serve ./report/temp')

    elif REPORT_TYPE == 'tm':
        pytest.main(['-vs', '--pytest-tmreport-name=testReport.html', '--pytest-tmreport-path=./report/tmreport'])
        webbrowser.open_new_tab(os.getcwd() + '/report/tmreport/testReport.html')
