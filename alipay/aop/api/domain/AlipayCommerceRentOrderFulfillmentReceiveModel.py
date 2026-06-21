#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FulfillmentAdditionalMediaInfo import FulfillmentAdditionalMediaInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRentOrderFulfillmentReceiveModel(AlipayModel):
    additional_media_list: Optional[List[FulfillmentAdditionalMediaInfo]] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    out_order_id: Optional[str] = None
    type: Optional[str] = None
    user_id: Optional[str] = None
