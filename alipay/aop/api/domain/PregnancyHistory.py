#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PregnancyHistory(AlipayModel):
    last_menstruation: Optional[str] = None
    pregnancy_status: Optional[str] = None
