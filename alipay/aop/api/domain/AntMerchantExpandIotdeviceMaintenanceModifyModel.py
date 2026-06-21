#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandIotdeviceMaintenanceModifyModel(AlipayModel):
    gmt_created: Optional[str] = None
    gmt_modified: Optional[str] = None
    install_order_id: Optional[str] = None
    memo: Optional[str] = None
    new_device_sn: Optional[str] = None
    old_device_sn: Optional[str] = None
    order_id: Optional[str] = None
    problem_type: Optional[str] = None
    repair_mobile: Optional[str] = None
    repair_name: Optional[str] = None
    shop_contact_mobile: Optional[str] = None
    shop_contact_name: Optional[str] = None
    shop_name: Optional[str] = None
    signed_alipay_id: Optional[str] = None
    supplier_sn: Optional[str] = None
