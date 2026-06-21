#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandIotdeviceOnlinedataUploadModel(AlipayModel):
    device_online_time: Optional[str] = None
    device_sn: Optional[str] = None
    policy_type: Optional[str] = None
    settled_alipay_id: Optional[str] = None
    shop_name: Optional[str] = None
    signed_alipay_id: Optional[str] = None
    supplier_sn: Optional[str] = None
    upload_date: Optional[str] = None
