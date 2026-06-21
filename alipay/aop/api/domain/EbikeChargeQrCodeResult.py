#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EbikeChargeQrCodeResult(AlipayModel):
    biz_no: Optional[str] = None
    link_code: Optional[str] = None
    qr_code: Optional[str] = None
    qr_code_url: Optional[str] = None
