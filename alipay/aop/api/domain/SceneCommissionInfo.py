#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CommissionInfo import CommissionInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SceneCommissionInfo(AlipayModel):
    commission_invalid_time: Optional[str] = None
    commission_list: Optional[List[CommissionInfo]] = None
    commission_mode: Optional[str] = None
    commission_scene: Optional[str] = None
    commission_valid_time: Optional[str] = None
    long_term: Optional[str] = None
    merchant_app_id: Optional[str] = None
