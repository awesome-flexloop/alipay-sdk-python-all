#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AccessReturnQrcode(AlipayModel):
    asset_purchase_id: Optional[str] = None
    express_no: Optional[str] = None
    out_biz_no: Optional[str] = None
    qrcode: Optional[str] = None
