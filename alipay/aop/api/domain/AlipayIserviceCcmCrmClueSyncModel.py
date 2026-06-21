#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCcmCrmClueSyncModel(AlipayModel):
    contact_name: Optional[str] = None
    ext_info: Optional[str] = None
    external_contact_id: Optional[str] = None
    mobile_phone: Optional[str] = None
    open_notify: Optional[str] = None
    tenant_id: Optional[str] = None
    use_virtual_phone: Optional[str] = None
    virtual_phone: Optional[str] = None
    virtual_phone_type: Optional[str] = None
