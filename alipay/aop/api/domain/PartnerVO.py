#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PartnerVO(AlipayModel):
    biz_status: Optional[str] = None
    partner_id: Optional[str] = None
    partner_name: Optional[str] = None
    short_code: Optional[str] = None
