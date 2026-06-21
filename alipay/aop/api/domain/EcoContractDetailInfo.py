#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EcoDetailLoanInfo import EcoDetailLoanInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcoContractDetailInfo(AlipayModel):
    is_free_portion: Optional[str] = None
    jump_url: Optional[str] = None
    loan_info: Optional[EcoDetailLoanInfo] = None
    source: Optional[str] = None
