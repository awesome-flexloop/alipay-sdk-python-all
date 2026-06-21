#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HonorRepayApplyTermDTO(AlipayModel):
    term_amount: Optional[str] = None
    term_interest: Optional[str] = None
    term_no: Optional[str] = None
    term_penalty: Optional[str] = None
    term_principal: Optional[str] = None
    term_violate_fee: Optional[str] = None
