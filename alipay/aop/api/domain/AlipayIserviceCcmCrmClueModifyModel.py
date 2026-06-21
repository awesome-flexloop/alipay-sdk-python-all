#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCcmCrmClueModifyModel(AlipayModel):
    contact_name: Optional[str] = None
    data_id: Optional[str] = None
    ext_info: Optional[str] = None
    mobile_phone: Optional[str] = None
    tenant_id: Optional[str] = None
