#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TuitionMoneyDTO import TuitionMoneyDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndrPoboManualOperationApplyRequestDTO(AlipayModel):
    memo: Optional[str] = None
    refund_amount: Optional[TuitionMoneyDTO] = None
    required_operation_type: Optional[str] = None
