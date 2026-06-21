#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FeeValue import FeeValue
from alipay.aop.api.domain.ValidStrategy import ValidStrategy
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFinancialnetAuthContractMerchantSignModel(AlipayModel):
    account_no: Optional[str] = None
    ext_info: Optional[str] = None
    fee_value: Optional[FeeValue] = None
    inst_id: Optional[str] = None
    open_id: Optional[str] = None
    scene_code: Optional[str] = None
    user_id: Optional[str] = None
    valid_strategy: Optional[ValidStrategy] = None
