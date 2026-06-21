#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZolozAuthenticationCustomerFaceverifyMatchModel(AlipayModel):
    auth_img: Optional[str] = None
    auth_img_channel: Optional[str] = None
    biz_id: Optional[str] = None
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    merchant_uid: Optional[str] = None
    ref_img: Optional[str] = None
    type: Optional[str] = None
