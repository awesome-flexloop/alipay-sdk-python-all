#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCardDeleteModel(AlipayModel):
    ext_info: Optional[str] = None
    out_serial_no: Optional[str] = None
    reason_code: Optional[str] = None
    target_card_no: Optional[str] = None
    target_card_no_type: Optional[str] = None
