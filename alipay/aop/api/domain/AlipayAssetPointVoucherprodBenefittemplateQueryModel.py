#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAssetPointVoucherprodBenefittemplateQueryModel(AlipayModel):
    asset_id: Optional[str] = None
    asset_type: Optional[str] = None
    product_code: Optional[str] = None
    user_id: Optional[str] = None
