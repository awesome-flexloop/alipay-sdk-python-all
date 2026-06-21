#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringPosPaymodeModifyModel(AlipayModel):
    accounting: Optional[str] = None
    enabled: Optional[str] = None
    fixed_amount: Optional[str] = None
    fixed_switch: Optional[str] = None
    income_ratio: Optional[str] = None
    old_pay_name: Optional[str] = None
    pay_code: Optional[str] = None
    pay_name: Optional[str] = None
    shop_id: Optional[str] = None
    sort: Optional[str] = None
    system: Optional[str] = None
