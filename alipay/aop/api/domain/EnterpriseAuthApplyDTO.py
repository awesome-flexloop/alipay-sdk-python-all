#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EnterpriseAuthApplyDTO(AlipayModel):
    apply_time: Optional[str] = None
    audit_status: Optional[str] = None
    auth_apply_id: Optional[str] = None
    enterprise_code: Optional[str] = None
    enterprise_name: Optional[str] = None
    legal_id_number: Optional[str] = None
    legal_name: Optional[str] = None
    license_end_date: Optional[str] = None
    license_img_url: Optional[str] = None
