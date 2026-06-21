#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialAntiepLinkedmallenergySyncModel(AlipayModel):
    amount: Optional[str] = None
    biz_context: Optional[str] = None
    item_id: Optional[str] = None
    lm_order_id: Optional[str] = None
    modified_time: Optional[str] = None
    open_id: Optional[str] = None
    order_status: Optional[str] = None
    pre_order_status: Optional[str] = None
    scene_code: Optional[str] = None
    sku_id: Optional[str] = None
    user_id: Optional[str] = None
