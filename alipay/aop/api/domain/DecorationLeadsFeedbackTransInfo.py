#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DecorationLeadsFeedbackTransInfo(AlipayModel):
    contract_id: Optional[str] = None
    deal_time: Optional[str] = None
    status: Optional[str] = None
