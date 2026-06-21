#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PetMarkIdDTO(AlipayModel):
    encryption_mark_id: Optional[str] = None
    mark_id: Optional[str] = None
