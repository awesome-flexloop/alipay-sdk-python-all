#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PayInfoBean(AlipayModel):
    end_time: Optional[str] = None
    mer_name: Optional[str] = None
    out_order_id: Optional[str] = None
    out_trans_id: Optional[str] = None
    pay_amt: Optional[str] = None
    thirdpay_mer_id: Optional[str] = None
    thirdpay_org: Optional[str] = None
    trans_amt: Optional[str] = None
    trans_time: Optional[str] = None
