#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneCommonGroupendorseSubmitModel(AlipayModel):
    endorse_fee: Optional[str] = None
    out_biz_no: Optional[str] = None
    partner_org_id: Optional[str] = None
    scene_code: Optional[str] = None
    sub_order_count: Optional[str] = None
    summary_endorse_order_no: Optional[str] = None
    summary_premium: Optional[str] = None
