#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ActivePayAndPrepayReverseCancelOpenApiOrder(AlipayModel):
    cancel_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    idempotent_no: Optional[str] = None
    ip_role_source: Optional[str] = None
    memo: Optional[str] = None
    operator: Optional[str] = None
    out_biz_no: Optional[str] = None
    settle_ip_role_id: Optional[str] = None
    source: Optional[str] = None
