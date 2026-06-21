#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InteOpWebSiteInfo(AlipayModel):
    web_home_screenshot: Optional[str] = None
    web_item_screenshot: Optional[str] = None
    web_pay_screenshot: Optional[str] = None
    web_sites: Optional[str] = None
    web_sites_loa: Optional[str] = None
    web_status: Optional[str] = None
    web_test_account: Optional[str] = None
    web_test_account_password: Optional[str] = None
