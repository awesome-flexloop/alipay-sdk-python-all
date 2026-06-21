#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdContractBasicCancelModel(AlipayModel):
    business: Optional[str] = None
    business_scene: Optional[str] = None
    comment: Optional[str] = None
    contract_code: Optional[str] = None
    operator: Optional[str] = None
    source_system_id: Optional[str] = None
    tenant: Optional[str] = None
