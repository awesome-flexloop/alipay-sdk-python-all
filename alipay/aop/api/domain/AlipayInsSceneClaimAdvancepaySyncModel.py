#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ClaimAdvancePaymentDTO import ClaimAdvancePaymentDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneClaimAdvancepaySyncModel(AlipayModel):
    advance_payment: Optional[ClaimAdvancePaymentDTO] = None
    claim_report_no: Optional[str] = None
    out_order_id: Optional[str] = None
    partner_org_id: Optional[str] = None
    policy_no: Optional[str] = None
