#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QrcodeEntity(AlipayModel):
    desk_id: Optional[str] = None
    qrcode_id: Optional[str] = None
    relation_id: Optional[str] = None
    shop_id: Optional[str] = None
