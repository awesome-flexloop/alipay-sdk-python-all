#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PayerDetailVO import PayerDetailVO
from alipay.aop.api.domain.ReferenceId import ReferenceId
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainDefinSaasPaymentPayModel(AlipayModel):
    order_pay_time: Optional[str] = None
    out_order_id: Optional[str] = None
    out_payee_id: Optional[ReferenceId] = None
    out_payer_id: Optional[ReferenceId] = None
    payer_detail: Optional[PayerDetailVO] = None
    platform_member_id: Optional[str] = None
