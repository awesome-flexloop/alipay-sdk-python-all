#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdContractStatusModifyModel(AlipayModel):
    business: Optional[str] = None
    business_scene: Optional[str] = None
    contract_code: Optional[str] = None
    contract_status: Optional[str] = None
    operator: Optional[str] = None
    source_system_id: Optional[str] = None
    tenant: Optional[str] = None
