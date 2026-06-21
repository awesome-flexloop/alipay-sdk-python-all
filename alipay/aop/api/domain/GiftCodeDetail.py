#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GiftCodeDetail(AlipayModel):
    group_id: Optional[str] = None
    id: Optional[str] = None
    qr_code_url: Optional[str] = None
