#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EscrowBusinessInfo(AlipayModel):
    app_type: Optional[str] = None
    image_id: Optional[str] = None
    mrch_biz_address: Optional[str] = None
    place_type: Optional[str] = None
    place_url: Optional[str] = None
