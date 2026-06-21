#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemDeliveryInfoSyncRequest(AlipayModel):
    camp_type: Optional[str] = None
    position_id: Optional[str] = None
