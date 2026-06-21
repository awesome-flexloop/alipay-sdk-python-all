#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RentInstallmentInfo import RentInstallmentInfo
from alipay.aop.api.domain.RentPlanCancelInfo import RentPlanCancelInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRentOrderRentplaninfoAppendModel(AlipayModel):
    cancel_info: Optional[RentPlanCancelInfo] = None
    installments: Optional[List[RentInstallmentInfo]] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    out_order_id: Optional[str] = None
    rent_end_time: Optional[str] = None
    type: Optional[str] = None
    user_id: Optional[str] = None
