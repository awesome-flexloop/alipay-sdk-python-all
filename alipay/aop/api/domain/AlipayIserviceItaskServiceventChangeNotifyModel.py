#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceItaskServiceventChangeNotifyModel(AlipayModel):
    customer_identity: Optional[str] = None
    customer_identity_type: Optional[str] = None
    memo: Optional[str] = None
    org_id: Optional[str] = None
    org_name: Optional[str] = None
    out_action_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_service_assess: Optional[str] = None
    out_service_end_time: Optional[str] = None
    out_service_record_id: Optional[str] = None
    out_service_start_time: Optional[str] = None
    out_service_state: Optional[str] = None
    out_service_type: Optional[str] = None
    summary: Optional[str] = None
    transfer_source: Optional[str] = None
