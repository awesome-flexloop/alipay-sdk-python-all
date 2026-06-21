#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCustomerBehaviorSyncModel(AlipayModel):
    behavior: Optional[str] = None
    behavior_content: Optional[str] = None
    contract_no: Optional[str] = None
    gmt_service: Optional[str] = None
    open_id: Optional[str] = None
    principal_type: Optional[str] = None
    service_id: Optional[str] = None
    subject_id: Optional[str] = None
    transaction_id: Optional[str] = None
    user_id: Optional[str] = None
