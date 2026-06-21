#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAssetPointVoucherprodBenefittemplateSettleModel(AlipayModel):
    asset_id: Optional[str] = None
    biz_dt: Optional[str] = None
    biz_no: Optional[str] = None
    partner_settle_id: Optional[str] = None
    partner_settle_id_type: Optional[str] = None
    settle_amount: Optional[str] = None
    settle_date: Optional[str] = None
    user_id: Optional[str] = None
