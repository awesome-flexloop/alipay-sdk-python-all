#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DiscountInfos import DiscountInfos
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaymentList(AlipayModel):
    amount: Optional[str] = None
    discount_amount: Optional[str] = None
    discount_infos: Optional[List[DiscountInfos]] = None
    ext_infos: Optional[str] = None
    online_payment_no: Optional[str] = None
    out_payment_id: Optional[str] = None
    payment_id: Optional[str] = None
    payment_method: Optional[str] = None
    user_identity: Optional[str] = None
    user_identity_type: Optional[str] = None
