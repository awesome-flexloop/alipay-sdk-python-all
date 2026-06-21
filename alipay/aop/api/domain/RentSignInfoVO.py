#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RentCreditInfoVO import RentCreditInfoVO
from alipay.aop.api.domain.RentDeductInfoVO import RentDeductInfoVO
from alipay.aop.api.domain.RentFundAuthFreezeInfoVO import RentFundAuthFreezeInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentSignInfoVO(AlipayModel):
    credit_info: Optional[RentCreditInfoVO] = None
    fund_auth_freeze_info: Optional[RentFundAuthFreezeInfoVO] = None
    rent_deduct_info: Optional[RentDeductInfoVO] = None
