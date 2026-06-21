#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRecycleMerchantassetWithdrawModel(AlipayModel):
    order_title: Optional[str] = None
    out_biz_no: Optional[str] = None
    remark: Optional[str] = None
    trans_amount: Optional[str] = None
