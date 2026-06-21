#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditPeUserCreditUnfreezeModel(AlipayModel):
    amount: Optional[str] = None
    buyer_id: Optional[str] = None
    ext_info: Optional[str] = None
    out_order_no: Optional[str] = None
    out_request_no: Optional[str] = None
    seller_id: Optional[str] = None
    sub_out_order_no: Optional[str] = None
    unfreeze_type: Optional[str] = None
