#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingPassInstanceQueryModel(AlipayModel):
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    pass_id: Optional[str] = None
    serial_number: Optional[str] = None
    tpl_id: Optional[str] = None
    user_id: Optional[str] = None
