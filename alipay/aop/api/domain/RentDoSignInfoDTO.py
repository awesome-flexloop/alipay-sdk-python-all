#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RentSignDeductInfoDTO import RentSignDeductInfoDTO
from alipay.aop.api.domain.RentSignFundAuthFreezeInfoDTO import RentSignFundAuthFreezeInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentDoSignInfoDTO(AlipayModel):
    fund_auth_freeze_info: Optional[RentSignFundAuthFreezeInfoDTO] = None
    rent_deduct_info: Optional[RentSignDeductInfoDTO] = None
