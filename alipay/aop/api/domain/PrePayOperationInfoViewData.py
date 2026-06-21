#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PrePayOperationInfoViewData(AlipayModel):
    logo: Optional[str] = None
    operation_bankcard_type: Optional[str] = None
    operation_desc: Optional[str] = None
    operation_display: Optional[str] = None
    operation_inst_id: Optional[str] = None
    operation_tip: Optional[str] = None
    pay_operation_info: Optional[str] = None
    promo_price: Optional[str] = None
    promo_type: Optional[str] = None
    threshold_amount: Optional[str] = None
