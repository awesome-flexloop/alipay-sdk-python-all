#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpNopenLicenseInitializeModel(AlipayModel):
    device_sign: Optional[str] = None
    item_id: Optional[str] = None
    mcu_id: Optional[str] = None
    public_key: Optional[str] = None
    se_uuid: Optional[str] = None
    sn: Optional[str] = None
    supplier_id: Optional[str] = None
    type: Optional[str] = None
