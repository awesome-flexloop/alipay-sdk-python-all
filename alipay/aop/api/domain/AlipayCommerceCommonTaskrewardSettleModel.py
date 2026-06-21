#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceCommonTaskrewardSettleModel(AlipayModel):
    hunter_id: Optional[str] = None
    hunter_open_id: Optional[str] = None
    operator: Optional[str] = None
    out_biz_no: Optional[str] = None
    reward_way: Optional[str] = None
    task_instance_id: Optional[str] = None
    unfreeze_time: Optional[str] = None
    valid_trade_amount: Optional[str] = None
