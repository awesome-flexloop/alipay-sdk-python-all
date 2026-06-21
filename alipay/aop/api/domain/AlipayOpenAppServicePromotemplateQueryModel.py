#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppServicePromotemplateQueryModel(AlipayModel):
    promo_booth_id: Optional[str] = None
    promo_booth_version: Optional[str] = None
