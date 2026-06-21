#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PaidOuterCardCycleInfoDTO import PaidOuterCardCycleInfoDTO
from alipay.aop.api.domain.PaidOuterCardPurchaseInfoDTO import PaidOuterCardPurchaseInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaidOuterCardExtraInfoDTO(AlipayModel):
    action: Optional[str] = None
    cycle_info: Optional[PaidOuterCardCycleInfoDTO] = None
    purchase_info: Optional[PaidOuterCardPurchaseInfoDTO] = None
