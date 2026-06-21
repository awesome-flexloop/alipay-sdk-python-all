#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FulfillmentBizInfo import FulfillmentBizInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FulfillmentInfoVO(AlipayModel):
    fulfillment_biz_info: Optional[FulfillmentBizInfo] = None
    fulfillment_id: Optional[str] = None
    open_id: Optional[str] = None
    trade_order_id: Optional[str] = None
    type: Optional[str] = None
    user_id: Optional[str] = None
