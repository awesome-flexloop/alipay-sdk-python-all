#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRetailMaterialtapjoySyncModel(AlipayModel):
    ad_id: Optional[str] = None
    brand_name: Optional[str] = None
    material_url: Optional[str] = None
