#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceCityfacilitatorNlinkUrlsecurityVerifyModel(AlipayModel):
    device_sign: Optional[str] = None
    mcu_uuid: Optional[str] = None
    public_key: Optional[str] = None
    se_uuid: Optional[str] = None
    supplier_id: Optional[str] = None
