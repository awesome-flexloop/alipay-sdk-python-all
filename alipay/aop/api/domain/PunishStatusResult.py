#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PunishStatusResult(AlipayModel):
    demand_code: Optional[str] = None
    entity_id: Optional[str] = None
    pc_relieve_url: Optional[str] = None
    relieve_url: Optional[str] = None
    status: Optional[str] = None
