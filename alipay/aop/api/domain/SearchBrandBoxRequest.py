#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SearchBrandBoxRequest(AlipayModel):
    brand_id: Optional[str] = None
    item_id: Optional[str] = None
    pid: Optional[str] = None
