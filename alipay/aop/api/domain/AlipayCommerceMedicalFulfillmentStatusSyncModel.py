#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FulfillmentDataInfo import FulfillmentDataInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalFulfillmentStatusSyncModel(AlipayModel):
    fulfillment_data: Optional[FulfillmentDataInfo] = None
    fulfillment_id: Optional[str] = None
    fulfillment_status: Optional[str] = None
    fulfillment_status_desc: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    trade_order_id: Optional[str] = None
    type: Optional[str] = None
    user_id: Optional[str] = None
