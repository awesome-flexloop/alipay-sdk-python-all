#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditPayClauseVO(AlipayModel):
    contract_key: Optional[str] = None
    contract_name: Optional[str] = None
    contract_url: Optional[str] = None
