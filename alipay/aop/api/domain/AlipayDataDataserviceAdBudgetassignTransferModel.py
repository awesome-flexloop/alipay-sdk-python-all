#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdBudgetassignTransferModel(AlipayModel):
    amount_total: Optional[str] = None
    assign_mod: Optional[str] = None
    benefit_amount: Optional[str] = None
    biz_scene: Optional[str] = None
    credit_principal_amount: Optional[str] = None
    marketing_amount: Optional[str] = None
    principal_amount: Optional[str] = None
    principal_tag: Optional[str] = None
