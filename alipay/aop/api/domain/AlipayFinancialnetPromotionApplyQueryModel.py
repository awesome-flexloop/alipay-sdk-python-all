#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFinancialnetPromotionApplyQueryModel(AlipayModel):
    apply_no: Optional[str] = None
    apply_open_id: Optional[str] = None
    apply_user_id: Optional[str] = None
