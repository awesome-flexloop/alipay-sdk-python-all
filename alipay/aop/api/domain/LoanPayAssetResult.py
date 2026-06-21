#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LoanPayInstallment import LoanPayInstallment
from alipay.aop.api.domain.MultiCurrencyMoneyVO import MultiCurrencyMoneyVO
from alipay.aop.api.domain.Refuse import Refuse
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LoanPayAssetResult(AlipayModel):
    account_no: Optional[str] = None
    available_amount: Optional[MultiCurrencyMoneyVO] = None
    enable: Optional[str] = None
    hint_texts: Optional[str] = None
    installments: Optional[List[LoanPayInstallment]] = None
    refuse_msg: Optional[Refuse] = None
    scheme_id: Optional[str] = None
