#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiMerchantThirdactivityQueryModel(AlipayModel):
    goods_id: Optional[str] = None
    invest_account: Optional[str] = None
    order_amount: Optional[str] = None
