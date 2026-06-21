#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BelongGreenMerchantInfo import BelongGreenMerchantInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceGreenItemUploadModel(AlipayModel):
    belong_merchant_info: Optional[BelongGreenMerchantInfo] = None
    data_operation: Optional[str] = None
    goods_id: Optional[str] = None
    goods_name: Optional[str] = None
    qr_code_list: Optional[str] = None
    upload_time: Optional[str] = None
