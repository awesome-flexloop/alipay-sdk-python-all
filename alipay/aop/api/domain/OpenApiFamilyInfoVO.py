#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiFamilyInfoVO(AlipayModel):
    family_count: Optional[str] = None
    family_img: Optional[str] = None
    family_max_count: Optional[str] = None
    family_state: Optional[str] = None
    family_url: Optional[str] = None
    prize_img: Optional[str] = None
    prize_name: Optional[str] = None
    sku_id: Optional[str] = None
