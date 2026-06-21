#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.NppQrCodeDTO import NppQrCodeDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NppShowQrCodeDataDTO(AlipayModel):
    address_des: Optional[str] = None
    goods_des: Optional[str] = None
    placard_url: Optional[str] = None
    qr_code_list: Optional[List[NppQrCodeDTO]] = None
    time_des: Optional[str] = None
