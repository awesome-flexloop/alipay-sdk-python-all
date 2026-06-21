#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContractConsultResultVO(AlipayModel):
    contract_no: Optional[str] = None
    need_approval: Optional[str] = None
