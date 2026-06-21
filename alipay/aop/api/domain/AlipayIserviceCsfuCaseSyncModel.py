#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCsfuCaseSyncModel(AlipayModel):
    biz_case_no: Optional[str] = None
    case_overdue_date: Optional[str] = None
    case_plans: Optional[str] = None
    commission_end_time: Optional[str] = None
    commission_start_time: Optional[str] = None
    contact_name: Optional[str] = None
    ext_info: Optional[str] = None
    external_contact_id: Optional[str] = None
    id_card_no: Optional[str] = None
    mobile_phone: Optional[str] = None
    tenant_id: Optional[str] = None
    user_type: Optional[str] = None
