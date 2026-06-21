#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FulfillmentInfo import FulfillmentInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpSceneFulfillmentlistSyncModel(AlipayModel):
    credit_order_no: Optional[str] = None
    fulfillment_info_list: Optional[List[FulfillmentInfo]] = None
