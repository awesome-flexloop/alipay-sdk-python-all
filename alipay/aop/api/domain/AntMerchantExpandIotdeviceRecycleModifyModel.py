#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandIotdeviceRecycleModifyModel(AlipayModel):
    device_sn: Optional[str] = None
    gmt_created: Optional[str] = None
    gmt_modified: Optional[str] = None
    install_order_id: Optional[str] = None
    memo: Optional[str] = None
    order_id: Optional[str] = None
    recycle_mobile: Optional[str] = None
    recycle_name: Optional[str] = None
    recycle_reason: Optional[str] = None
    report_mobile: Optional[str] = None
    report_name: Optional[str] = None
    shop_contact_mobile: Optional[str] = None
    shop_contact_name: Optional[str] = None
    signed_alipay_id: Optional[str] = None
    supplier_sn: Optional[str] = None
