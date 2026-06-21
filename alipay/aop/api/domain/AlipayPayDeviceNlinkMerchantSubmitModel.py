#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MerchantContent import MerchantContent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPayDeviceNlinkMerchantSubmitModel(AlipayModel):
    biz_code: Optional[str] = None
    merchant_content: Optional[MerchantContent] = None
    sn: Optional[str] = None
    sub_biz_code: Optional[str] = None
    supplier_id: Optional[str] = None
