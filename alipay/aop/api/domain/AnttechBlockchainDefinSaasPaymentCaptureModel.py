#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ReferenceId import ReferenceId
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainDefinSaasPaymentCaptureModel(AlipayModel):
    capture_amount: Optional[str] = None
    capture_currency: Optional[str] = None
    out_order_id: Optional[str] = None
    out_payer_id: Optional[ReferenceId] = None
    out_request_id: Optional[str] = None
    platform_member_id: Optional[str] = None
