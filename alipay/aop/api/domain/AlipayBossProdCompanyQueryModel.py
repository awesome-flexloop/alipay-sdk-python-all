#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdCompanyQueryModel(AlipayModel):
    business_id: Optional[str] = None
    key_word: Optional[str] = None
    source_system_id: Optional[str] = None
    tenant: Optional[str] = None
