#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringOrderInfoSyncModel(AlipayModel):
    action: Optional[str] = None
    action_info: Optional[str] = None
    order_id: Optional[str] = None
