#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ConsultExtendInfo(AlipayModel):
    campaign_type: Optional[str] = None
    card_bin: Optional[str] = None
    card_type: Optional[str] = None
    inst_id: Optional[str] = None
