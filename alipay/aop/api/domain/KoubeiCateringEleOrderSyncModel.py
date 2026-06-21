#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringEleOrderSyncModel(AlipayModel):
    action: Optional[str] = None
    alipay_user_id: Optional[str] = None
    data: Optional[str] = None
    source: Optional[str] = None
