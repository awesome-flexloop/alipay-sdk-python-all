#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ContactPersonInfo import ContactPersonInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BaseInfo(AlipayModel):
    alipay_fuwu_name: Optional[str] = None
    app_name: Optional[str] = None
    contact_info: Optional[List[ContactPersonInfo]] = None
    logo_pic: Optional[str] = None
    mcc_code: Optional[str] = None
    short_name: Optional[str] = None
    special_license_pic: Optional[str] = None
    usage_scenario: Optional[str] = None
    web_address: Optional[str] = None
    web_auth_pic: Optional[str] = None
    weixin_public_name: Optional[str] = None
