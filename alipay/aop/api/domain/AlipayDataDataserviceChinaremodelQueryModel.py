#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceChinaremodelQueryModel(AlipayModel):
    id: Optional[str] = None
    rule_id: Optional[str] = None
    trans_id: Optional[str] = None
