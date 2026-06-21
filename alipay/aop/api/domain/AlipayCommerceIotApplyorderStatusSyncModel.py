#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotApplyorderStatusSyncModel(AlipayModel):
    apply_order_status: Optional[str] = None
    asset_apply_order_id: Optional[str] = None
