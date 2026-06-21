#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneCommonEndorseperiodApplyModel(AlipayModel):
    expected_effect_end_time: Optional[str] = None
    expected_effect_start_time: Optional[str] = None
    idempotent_no: Optional[str] = None
    out_order_id: Optional[str] = None
    partner_org_id: Optional[str] = None
    pre_order_id: Optional[str] = None
