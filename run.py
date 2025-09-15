import pytest
import os
if __name__ == '__main__':

    pytest.main(["./case", "-s", '--alluredir=tmp'])
    os.system('allure generate tmp -o allureport --clean')