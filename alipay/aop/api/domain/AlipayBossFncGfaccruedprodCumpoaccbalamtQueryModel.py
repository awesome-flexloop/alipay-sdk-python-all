#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncGfaccruedprodCumpoaccbalamtQueryModel(AlipayModel):
    account_period: Optional[str] = None
    po_no: Optional[str] = None
