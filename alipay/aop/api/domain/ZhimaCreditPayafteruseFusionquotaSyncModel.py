#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CreditMoney import CreditMoney
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditPayafteruseFusionquotaSyncModel(AlipayModel):
    category_id: Optional[str] = None
    credit_agreement_id: Optional[str] = None
    request_id: Optional[str] = None
    total_quota: Optional[CreditMoney] = None
    zm_service_id: Optional[str] = None
