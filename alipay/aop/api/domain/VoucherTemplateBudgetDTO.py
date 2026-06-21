#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherTemplateBudgetDTO(AlipayModel):
    current_amount: Optional[str] = None
    mode: Optional[str] = None
    template_id: Optional[str] = None
    total_amount: Optional[str] = None
