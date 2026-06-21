#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QueryUserChargeInstAndAreaInfo(AlipayModel):
    charge_inst: Optional[str] = None
    charge_inst_name: Optional[str] = None
    city: Optional[str] = None
    city_code: Optional[str] = None
    pay_count: Optional[str] = None
    pay_date: Optional[str] = None
    sub_biz_type: Optional[str] = None
    user_id: Optional[str] = None
