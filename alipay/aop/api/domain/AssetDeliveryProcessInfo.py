#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetDeliveryProcessInfo(AlipayModel):
    assign_item_id: Optional[str] = None
    batch_no: Optional[str] = None
    count: Optional[str] = None
    delivery_process_no: Optional[str] = None
    item_id: Optional[str] = None
