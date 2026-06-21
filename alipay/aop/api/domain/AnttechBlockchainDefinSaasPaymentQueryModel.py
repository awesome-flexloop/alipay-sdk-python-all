#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ReferenceId import ReferenceId
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainDefinSaasPaymentQueryModel(AlipayModel):
    out_order_id: Optional[str] = None
    out_payer_id: Optional[ReferenceId] = None
    platform_member_id: Optional[str] = None
