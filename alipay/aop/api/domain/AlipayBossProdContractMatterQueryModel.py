#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdContractMatterQueryModel(AlipayModel):
    contract_code: Optional[str] = None
    operator: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    tenant: Optional[str] = None
