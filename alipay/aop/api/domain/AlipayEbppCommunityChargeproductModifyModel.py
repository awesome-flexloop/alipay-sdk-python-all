#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppCommunityChargeproductModifyModel(AlipayModel):
    community_short_name: Optional[str] = None
    maintaining_end: Optional[str] = None
    maintaining_start: Optional[str] = None
