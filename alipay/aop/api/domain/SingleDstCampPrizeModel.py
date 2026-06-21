#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SingleDstCampPrizeModel(AlipayModel):
    budget_id: Optional[str] = None
    id: Optional[str] = None
    reduce_amt: Optional[str] = None
