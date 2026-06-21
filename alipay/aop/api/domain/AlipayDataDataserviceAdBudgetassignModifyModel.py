#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdBudgetassignModifyModel(AlipayModel):
    after_principal_amount_yuan: Optional[str] = None
    alipay_pid: Optional[str] = None
    amount_yuan: Optional[str] = None
    assign_mod: Optional[str] = None
    benefit_amount: Optional[str] = None
    biz_scene: Optional[str] = None
    biz_token: Optional[str] = None
    marketing_amount_yuan: Optional[str] = None
    principal_amount_yuan: Optional[str] = None
    principal_tag: Optional[str] = None
