#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PoCumAccruedBalanceAmtDetailDTO import PoCumAccruedBalanceAmtDetailDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PoCumAccruedBalanceAmtDTO(AlipayModel):
    account_period: Optional[str] = None
    accrued_balance_detail_list: Optional[List[PoCumAccruedBalanceAmtDetailDTO]] = None
    close_accounted_status: Optional[str] = None
