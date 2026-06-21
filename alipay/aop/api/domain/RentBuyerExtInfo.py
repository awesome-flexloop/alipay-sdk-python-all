#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RentAddress import RentAddress
from alipay.aop.api.domain.RentFile import RentFile
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentBuyerExtInfo(AlipayModel):
    cert_address: Optional[RentAddress] = None
    cert_back_pic: Optional[RentFile] = None
    cert_expire_time: Optional[str] = None
    cert_font_pic: Optional[RentFile] = None
    cert_no: Optional[str] = None
    cert_start_time: Optional[str] = None
    live_pic: Optional[RentFile] = None
    mobile: Optional[str] = None
    name: Optional[str] = None
