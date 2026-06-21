#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenFundComponentDetailDTO(AlipayModel):
    amount: Optional[str] = None
    cash: Optional[str] = None
    component_id: Optional[str] = None
    component_type: Optional[str] = None
    fund_account: Optional[str] = None
    fund_sub_account: Optional[str] = None
    fund_type: Optional[str] = None
