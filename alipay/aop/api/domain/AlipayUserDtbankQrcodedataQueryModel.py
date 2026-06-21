#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserDtbankQrcodedataQueryModel(AlipayModel):
    data_date: Optional[str] = None
    qrcode_id: Optional[str] = None
    qrcode_out_id: Optional[str] = None
