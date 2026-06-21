#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRentRiskConsultModel(AlipayModel):
    alipay_open_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    consult_risk_types: Optional[str] = None
    out_biz_no: Optional[str] = None
    risk_biz_scene: Optional[str] = None
