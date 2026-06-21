#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RentCreditInfoDTO import RentCreditInfoDTO
from alipay.aop.api.domain.RentDeductInfoDTO import RentDeductInfoDTO
from alipay.aop.api.domain.RentFundAuthFreezeInfoDTO import RentFundAuthFreezeInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentSignInfoDTO(AlipayModel):
    credit_info: Optional[RentCreditInfoDTO] = None
    fund_auth_freeze_info: Optional[RentFundAuthFreezeInfoDTO] = None
    rent_deduct_info: Optional[RentDeductInfoDTO] = None
