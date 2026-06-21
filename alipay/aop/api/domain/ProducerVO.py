#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ProducerVO(AlipayModel):
    biz_status: Optional[str] = None
    business_desc: Optional[str] = None
    certificate_desc: Optional[str] = None
    producer_id: Optional[str] = None
    producer_name: Optional[str] = None
    short_code: Optional[str] = None
