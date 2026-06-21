#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetCertInfo(AlipayModel):
    card_no: Optional[str] = None
    card_pwd: Optional[str] = None
    card_template_id: Optional[str] = None
    denomination: Optional[str] = None
    order_id: Optional[str] = None
