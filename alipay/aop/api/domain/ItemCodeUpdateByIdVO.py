#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemCodeUpdateByIdVO(AlipayModel):
    source_item_id: Optional[str] = None
    target_item_code: Optional[str] = None
