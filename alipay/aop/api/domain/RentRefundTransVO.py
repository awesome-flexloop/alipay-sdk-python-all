#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RentRefundItemVO import RentRefundItemVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentRefundTransVO(AlipayModel):
    out_request_no: Optional[str] = None
    real_refund_time: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_items: Optional[List[RentRefundItemVO]] = None
    status: Optional[str] = None
