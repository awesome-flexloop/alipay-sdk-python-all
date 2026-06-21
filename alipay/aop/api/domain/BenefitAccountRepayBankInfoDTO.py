#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitAccountRepayBankInfoDTO(AlipayModel):
    repay_bank_code: Optional[str] = None
    repay_branch_name: Optional[str] = None
    repay_city: Optional[str] = None
    repay_inst_id: Optional[str] = None
    repay_name: Optional[str] = None
    repay_no: Optional[str] = None
    repay_province: Optional[str] = None
