#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSupplychainPoolSignadvanceSyncModel(AlipayModel):
    alipay_id: Optional[str] = None
    channel_tag: Optional[str] = None
    data_org_ip_role_id: Optional[str] = None
    operate_category: Optional[str] = None
    operate_type: Optional[str] = None
    reject_msg: Optional[str] = None
