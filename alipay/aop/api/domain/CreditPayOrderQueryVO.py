#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditPayOrderQueryVO(AlipayModel):
    acc_amt: Optional[str] = None
    pay_amt: Optional[str] = None
    pay_order_no: Optional[str] = None
    refund_af_acc_amt: Optional[str] = None
    refund_bef_acc_amt: Optional[str] = None
    repay_amt: Optional[str] = None
