#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCustomerFulfillmentSyncModel(AlipayModel):
    ext_info: Optional[str] = None
    gmt_service: Optional[str] = None
    open_id: Optional[str] = None
    service_id: Optional[str] = None
    subject_delta_num: Optional[str] = None
    subject_id: Optional[str] = None
    subject_type: Optional[str] = None
    transaction_id: Optional[str] = None
    user_id: Optional[str] = None
