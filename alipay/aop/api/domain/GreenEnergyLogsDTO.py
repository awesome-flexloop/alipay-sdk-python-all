#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GreenEnergyLogsDTO(AlipayModel):
    energy_amount: Optional[str] = None
    energy_desc: Optional[str] = None
    energy_tags: Optional[str] = None
    goods_name: Optional[str] = None
    log_id: Optional[str] = None
    record_time: Optional[str] = None
    result_code: Optional[str] = None
    result_message: Optional[str] = None
    status: Optional[str] = None
