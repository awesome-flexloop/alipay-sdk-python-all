#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InteOpHtmlFiveInfo(AlipayModel):
    h_5_extra_pic: Optional[str] = None
    h_5_home_screenshot: Optional[str] = None
    h_5_item_screenshot: Optional[str] = None
    h_5_memo: Optional[str] = None
    h_5_pay_screenshot: Optional[str] = None
    h_5_sites: Optional[str] = None
    h_5_sites_loa: Optional[str] = None
    h_5_status: Optional[str] = None
    h_5_test_account: Optional[str] = None
    h_5_test_account_password: Optional[str] = None
