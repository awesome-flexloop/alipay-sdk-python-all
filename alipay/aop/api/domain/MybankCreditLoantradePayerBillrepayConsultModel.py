#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CreditPayUserVO import CreditPayUserVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoantradePayerBillrepayConsultModel(AlipayModel):
    bill_no: Optional[str] = None
    biz_scene: Optional[str] = None
    sub_biz_scene: Optional[str] = None
    user_info: Optional[CreditPayUserVO] = None
