#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceWaterUsertaskModifyModel(AlipayModel):
    change_type: Optional[str] = None
    goods_exception_desc: Optional[str] = None
    pay_amount: Optional[str] = None
    task_id: Optional[str] = None
    user_task_id: Optional[str] = None
