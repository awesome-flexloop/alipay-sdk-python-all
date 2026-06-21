#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceAcommunicationEventSyncModel(AlipayModel):
    bill_key: Optional[str] = None
    biz_type: Optional[str] = None
    category: Optional[str] = None
    channel: Optional[str] = None
    event_time: Optional[str] = None
    event_type: Optional[str] = None
    flow_id: Optional[str] = None
    open_id: Optional[str] = None
    partner_name: Optional[str] = None
    product_id: Optional[str] = None
    sku_info: Optional[str] = None
    sub_biz_type: Optional[str] = None
    user_id: Optional[str] = None
