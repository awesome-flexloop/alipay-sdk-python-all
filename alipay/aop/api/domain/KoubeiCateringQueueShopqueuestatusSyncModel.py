#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ShopQueueStatus import ShopQueueStatus
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringQueueShopqueuestatusSyncModel(AlipayModel):
    out_shop_id: Optional[str] = None
    queue_list: Optional[List[ShopQueueStatus]] = None
    shop_id: Optional[str] = None
    shop_state: Optional[str] = None
    sync_timestamp: Optional[str] = None
