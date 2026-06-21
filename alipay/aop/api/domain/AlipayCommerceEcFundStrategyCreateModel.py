#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EcPayRestriction import EcPayRestriction
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcFundStrategyCreateModel(AlipayModel):
    enterprise_id: Optional[str] = None
    fund_account_id: Optional[str] = None
    name: Optional[str] = None
    restrictions: Optional[List[EcPayRestriction]] = None
