#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PrePayApplyCancelOrder import PrePayApplyCancelOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncGfsettleprodPrepaymentCancelModel(AlipayModel):
    prepay_apply_cancel_order: Optional[PrePayApplyCancelOrder] = None
