#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Member import Member
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSupplychainCreditpayOrderQueryModel(AlipayModel):
    custom_info: Optional[Member] = None
    end_date: Optional[str] = None
    items_per_page: Optional[str] = None
    mybk_auth_scene_code: Optional[str] = None
    mybk_auth_token: Optional[str] = None
    page: Optional[str] = None
    plan_id: Optional[str] = None
    start_date: Optional[str] = None
    status: Optional[str] = None
    trade_source: Optional[str] = None
