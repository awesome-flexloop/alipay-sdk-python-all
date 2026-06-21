#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SettleEntity(AlipayModel):
    settle_entity_biz_type: Optional[str] = None
    settle_entity_id: Optional[str] = None
    settle_entity_type: Optional[str] = None
