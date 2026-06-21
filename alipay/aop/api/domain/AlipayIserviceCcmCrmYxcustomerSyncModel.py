#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.YxContactInfo import YxContactInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCcmCrmYxcustomerSyncModel(AlipayModel):
    contact_info_list: Optional[List[YxContactInfo]] = None
    customer_id: Optional[str] = None
    ext_info: Optional[str] = None
    tenant_id: Optional[str] = None
