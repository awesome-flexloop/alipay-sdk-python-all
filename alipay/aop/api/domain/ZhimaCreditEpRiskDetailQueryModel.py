#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpRiskDetailQueryModel(AlipayModel):
    ep_cert_no: Optional[str] = None
    ep_name: Optional[str] = None
    page_number: Optional[str] = None
    page_size: Optional[str] = None
    risk_strategy_id: Optional[str] = None
    scene_code: Optional[str] = None
