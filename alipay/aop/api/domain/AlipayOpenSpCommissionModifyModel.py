#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CommissionInfo import CommissionInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpCommissionModifyModel(AlipayModel):
    commission_list: Optional[List[CommissionInfo]] = None
    commission_scene: Optional[str] = None
    merchant_id: Optional[str] = None
    merchant_logon_id: Optional[str] = None
