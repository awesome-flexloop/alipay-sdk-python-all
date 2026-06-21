#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExtInfoMap import ExtInfoMap
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationGamemarketingBenefitVerifyModel(AlipayModel):
    activity_code: Optional[str] = None
    benefit_strategy_ext_info: Optional[List[ExtInfoMap]] = None
    trade_no: Optional[str] = None
    user_account: Optional[str] = None
    voucher_code: Optional[str] = None
