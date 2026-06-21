#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ShopQueue import ShopQueue
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringQueueShopqueueinfoSyncModel(AlipayModel):
    out_shop_id: Optional[str] = None
    queue_list: Optional[List[ShopQueue]] = None
    shop_id: Optional[str] = None
    sync_timestamp: Optional[str] = None
