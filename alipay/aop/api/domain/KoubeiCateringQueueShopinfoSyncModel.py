#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringQueueShopinfoSyncModel(AlipayModel):
    discard_off: Optional[str] = None
    discount_desc: Optional[str] = None
    distance_limit: Optional[str] = None
    notice: Optional[str] = None
    out_shop_id: Optional[str] = None
    shop_id: Optional[str] = None
    show_order_wait_time: Optional[str] = None
    show_wait_time: Optional[str] = None
    sync_timestamp: Optional[str] = None
