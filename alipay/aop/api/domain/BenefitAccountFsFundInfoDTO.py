#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BenefitAccountRecycleInfoDTO import BenefitAccountRecycleInfoDTO
from alipay.aop.api.domain.BenefitAccountRepayBankInfoDTO import BenefitAccountRepayBankInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitAccountFsFundInfoDTO(AlipayModel):
    amount: Optional[str] = None
    current_amount: Optional[str] = None
    fund_principal: Optional[str] = None
    fund_provider: Optional[str] = None
    fund_type: Optional[str] = None
    fund_user_id: Optional[str] = None
    recycle_info: Optional[BenefitAccountRecycleInfoDTO] = None
    repay_bank_info: Optional[BenefitAccountRepayBankInfoDTO] = None
