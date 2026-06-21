#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MarketingDeliveryDetail(AlipayModel):
    bind_id_list: Optional[str] = None
    detail_id: Optional[str] = None
    gmt_end: Optional[str] = None
    gmt_start: Optional[str] = None
    name: Optional[str] = None
    status: Optional[str] = None
