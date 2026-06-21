#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CplifeResidentInfo(AlipayModel):
    entity_id: Optional[str] = None
    idcard_no: Optional[str] = None
    name: Optional[str] = None
    out_entity_id: Optional[str] = None
    out_resident_id: Optional[str] = None
    type: Optional[str] = None
