#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RentRefundTransVO import RentRefundTransVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentRefundInfoVO(AlipayModel):
    out_trade_no: Optional[str] = None
    pay_amount: Optional[str] = None
    rent_refund_trans_infos: Optional[List[RentRefundTransVO]] = None
    trade_no: Optional[str] = None
