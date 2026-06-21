#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.IotSpeechContentConfig import IotSpeechContentConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantIndirectIotcoverBindModel(AlipayModel):
    agreement_no: Optional[str] = None
    device_id: Optional[str] = None
    encode_url: Optional[str] = None
    merchant_name: Optional[str] = None
    screen_pay_qr_link: Optional[str] = None
    smid: Optional[str] = None
    speech_content: Optional[IotSpeechContentConfig] = None
    supplier_id: Optional[str] = None
