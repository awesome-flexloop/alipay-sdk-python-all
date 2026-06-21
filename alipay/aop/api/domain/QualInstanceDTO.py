#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QualInstanceDTO(AlipayModel):
    gmt_active: Optional[str] = None
    gmt_apply: Optional[str] = None
    gmt_expired: Optional[str] = None
    gmt_use: Optional[str] = None
    qual_id: Optional[str] = None
    qual_instance_id: Optional[str] = None
    status: Optional[str] = None
