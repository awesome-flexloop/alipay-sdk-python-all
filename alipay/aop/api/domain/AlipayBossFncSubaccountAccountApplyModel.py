#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ApplySubAccountAndBindOrder import ApplySubAccountAndBindOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncSubaccountAccountApplyModel(AlipayModel):
    apply_sub_account_and_bind_order: Optional[ApplySubAccountAndBindOrder] = None
