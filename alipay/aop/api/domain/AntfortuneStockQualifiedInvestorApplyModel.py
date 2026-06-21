#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneStockQualifiedInvestorApplyModel(AlipayModel):
    id_number_encrypt: Optional[str] = None
