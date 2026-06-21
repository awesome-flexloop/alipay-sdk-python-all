#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MpcRefundReason(AlipayModel):
    proof_required: Optional[str] = None
    reason_text_id: Optional[str] = None
    reason_tips: Optional[str] = None
    refund_desc_required: Optional[str] = None
