#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InstitutionScopeInfo(AlipayModel):
    adapter_type: Optional[str] = None
    owner_id_list: Optional[str] = None
    owner_type: Optional[str] = None
