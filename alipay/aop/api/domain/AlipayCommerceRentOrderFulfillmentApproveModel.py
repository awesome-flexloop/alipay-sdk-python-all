#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FulfillmentApproveExtraInfo import FulfillmentApproveExtraInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRentOrderFulfillmentApproveModel(AlipayModel):
    extra_info: Optional[FulfillmentApproveExtraInfo] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    out_order_id: Optional[str] = None
    reason_code: Optional[str] = None
    user_id: Optional[str] = None
