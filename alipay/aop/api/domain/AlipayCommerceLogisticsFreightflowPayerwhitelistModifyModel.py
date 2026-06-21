#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FreightFlowAllowedAccount import FreightFlowAllowedAccount
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsFreightflowPayerwhitelistModifyModel(AlipayModel):
    allowed_account_white_list: Optional[List[FreightFlowAllowedAccount]] = None
    logistics_code: Optional[str] = None
    mode: Optional[str] = None
    owner_account_no: Optional[str] = None
    owner_account_type: Optional[str] = None
    scene: Optional[str] = None
