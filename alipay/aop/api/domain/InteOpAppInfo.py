#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InteOpAppInfo(AlipayModel):
    app_auth_pic: Optional[str] = None
    app_download_link: Optional[str] = None
    app_home_screenshot: Optional[str] = None
    app_item_screenshot: Optional[str] = None
    app_market: Optional[str] = None
    app_name: Optional[str] = None
    app_pay_screenshot: Optional[str] = None
    app_status: Optional[str] = None
    app_test_account: Optional[str] = None
    app_test_account_password: Optional[str] = None
    app_type: Optional[str] = None
    in_app_screenshot: Optional[str] = None
