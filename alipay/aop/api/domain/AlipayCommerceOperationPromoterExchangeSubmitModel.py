#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationPromoterExchangeSubmitModel(AlipayModel):
    exchange_token: Optional[str] = None
    item_code: Optional[str] = None
    pid: Optional[str] = None
    point_amount: Optional[str] = None
    task_code: Optional[str] = None
    user_id: Optional[str] = None
