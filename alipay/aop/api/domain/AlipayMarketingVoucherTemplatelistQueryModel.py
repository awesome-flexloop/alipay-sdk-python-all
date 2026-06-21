#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingVoucherTemplatelistQueryModel(AlipayModel):
    create_end_time: Optional[str] = None
    create_start_time: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
