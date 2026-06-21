#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandEcoNfcBindModel(AlipayModel):
    eco_code: Optional[str] = None
    nfc_token: Optional[str] = None
    tag_id: Optional[str] = None
    upload_qrcode_url: Optional[str] = None
