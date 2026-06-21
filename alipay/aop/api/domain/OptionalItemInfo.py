#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OptionalItemInfo(AlipayModel):
    apply_count: Optional[str] = None
    optional_item_id: Optional[str] = None
