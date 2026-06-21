#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTravelShopSyncresultQueryModel(AlipayModel):
    out_shop_id: Optional[str] = None
    sync_order_id: Optional[str] = None
