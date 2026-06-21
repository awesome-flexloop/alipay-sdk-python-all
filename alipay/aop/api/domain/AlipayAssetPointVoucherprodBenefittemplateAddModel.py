#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAssetPointVoucherprodBenefittemplateAddModel(AlipayModel):
    amount: Optional[str] = None
    asset_id: Optional[str] = None
    asset_type: Optional[str] = None
    biz_dt: Optional[str] = None
    biz_no: Optional[str] = None
    user_id: Optional[str] = None
