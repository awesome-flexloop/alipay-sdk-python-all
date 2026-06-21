#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AdUser(AlipayModel):
    company_license: Optional[str] = None
    company_name: Optional[str] = None
    company_trade: Optional[str] = None
    first_trade_id: Optional[str] = None
    icp_license: Optional[str] = None
    icp_license_url: Optional[str] = None
    register_place: Optional[str] = None
    second_trade_id: Optional[str] = None
    telephone: Optional[str] = None
    third_user_id: Optional[str] = None
    user_mail: Optional[str] = None
    user_name: Optional[str] = None
