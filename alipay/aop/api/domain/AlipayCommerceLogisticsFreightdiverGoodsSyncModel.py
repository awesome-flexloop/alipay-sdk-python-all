#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsFreightdiverGoodsSyncModel(AlipayModel):
    open_id: Optional[str] = None
    order_name: Optional[str] = None
    order_no: Optional[str] = None
    order_time: Optional[str] = None
    order_url: Optional[str] = None
    user_id: Optional[str] = None
