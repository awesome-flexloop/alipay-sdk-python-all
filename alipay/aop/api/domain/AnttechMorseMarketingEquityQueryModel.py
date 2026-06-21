#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechMorseMarketingEquityQueryModel(AlipayModel):
    out_biz_no: Optional[str] = None
    resource_id: Optional[str] = None
    send_type: Optional[str] = None
