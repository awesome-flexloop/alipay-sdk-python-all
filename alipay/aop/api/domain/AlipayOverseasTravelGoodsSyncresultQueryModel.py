#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTravelGoodsSyncresultQueryModel(AlipayModel):
    out_goods_id: Optional[str] = None
    out_shop_id: Optional[str] = None
    sync_order_id: Optional[str] = None
