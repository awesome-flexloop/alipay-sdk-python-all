#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SceneCommissionInfo import SceneCommissionInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpCommissionCreateModel(AlipayModel):
    commission_info_list: Optional[List[SceneCommissionInfo]] = None
    merchant_id: Optional[str] = None
    merchant_logon_id: Optional[str] = None
    merchant_name: Optional[str] = None
