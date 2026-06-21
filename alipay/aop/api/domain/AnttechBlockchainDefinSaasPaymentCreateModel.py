#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AcquireOrder import AcquireOrder
from alipay.aop.api.domain.FundOrder import FundOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainDefinSaasPaymentCreateModel(AlipayModel):
    acquire_order: Optional[AcquireOrder] = None
    fund_mode: Optional[str] = None
    fund_order: Optional[FundOrder] = None
    order_type: Optional[str] = None
    out_request_id: Optional[str] = None
    platform_member_id: Optional[str] = None
