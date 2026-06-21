#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpSceneFulfillmentSyncModel(AlipayModel):
    biz_ext_param: Optional[str] = None
    biz_time: Optional[str] = None
    credit_order_no: Optional[str] = None
    out_order_no: Optional[str] = None
