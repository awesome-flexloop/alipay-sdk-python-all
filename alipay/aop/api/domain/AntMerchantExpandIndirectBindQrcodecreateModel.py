#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandIndirectBindQrcodecreateModel(AlipayModel):
    action: Optional[str] = None
    out_biz_no: Optional[str] = None
    sub_merchant_id: Optional[str] = None
