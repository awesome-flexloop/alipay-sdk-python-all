#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CreditPayAssetBaseVO import CreditPayAssetBaseVO
from alipay.aop.api.domain.CreditPayInstallmentDetailVO import CreditPayInstallmentDetailVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditPayInstallmentAssetVO(AlipayModel):
    base_info: Optional[CreditPayAssetBaseVO] = None
    installment_details: Optional[List[CreditPayInstallmentDetailVO]] = None
