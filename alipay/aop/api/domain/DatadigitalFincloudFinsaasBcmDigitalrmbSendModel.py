#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DatadigitalFincloudFinsaasBcmDigitalrmbSendModel(AlipayModel):
    phone_num_encrypt: Optional[str] = None
    sms_code: Optional[str] = None
    web_page_url: Optional[str] = None
